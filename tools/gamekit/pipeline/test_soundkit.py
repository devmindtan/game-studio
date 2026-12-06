"""Unit tests of soundkit (gamekit audio test)."""

import json
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import soundkit as sk  # noqa: E402


class SoundkitTest(unittest.TestCase):
    def test_note_freq(self):
        self.assertAlmostEqual(sk.note_freq("A4"), 440.0, places=3)
        self.assertAlmostEqual(sk.note_freq("A3"), 220.0, places=3)
        self.assertAlmostEqual(sk.note_freq("C#4"), sk.note_freq("Db4"), places=6)
        self.assertAlmostEqual(sk.note_freq("A4", octave_shift=-1), 220.0, places=3)
        with self.assertRaises(sk.AudioError):
            sk.note_freq("H4")

    def test_sfx_is_deterministic_and_normalized(self):
        spec = {"wave": "noise", "freq": 3000, "decay": 0.2, "volume": 0.6, "seed": 3}
        a, b = sk.render_sfx(spec), sk.render_sfx(spec)
        self.assertEqual(a, b)
        self.assertAlmostEqual(max(abs(v) for v in a), 0.6, places=6)

    def test_length_follows_envelope_and_delay(self):
        s = sk.render_sfx({"layers": [{"attack": 0.0, "sustain": 0.1, "decay": 0.1},
                                      {"delay": 0.3, "attack": 0.0, "sustain": 0.05, "decay": 0.05}]})
        self.assertAlmostEqual(len(s) / sk.RATE, 0.4, delta=0.01)

    def test_check_refuses_clipping_silence_and_long_sfx(self):
        with self.assertRaises(sk.AudioError):
            sk.check("sfx", "x", [0.0, 1.0])
        with self.assertRaises(sk.AudioError):
            sk.check("sfx", "x", [0.0, 0.01])
        with self.assertRaises(sk.AudioError):
            sk.check("sfx", "x", [0.5] * int(sk.RATE * 3))
        self.assertEqual(sk.check("music", "x", [0.5] * int(sk.RATE * 3))["seconds"], 3.0)

    def test_song_length_is_steps_times_step(self):
        song = {"bpm": 120, "steps_per_beat": 4, "tracks": [
            {"wave": "square", "pattern": "C4 - E4 . | G4 - - ."},
            {"wave": "drums", "pattern": "k . h . s . h ."}]}
        s = sk.render_song(song)
        self.assertAlmostEqual(len(s) / sk.RATE, 8 * 0.125, delta=0.002)

    def test_build_writes_wavs_and_removes_stale(self):
        with tempfile.TemporaryDirectory() as d:
            g = Path(d)
            src = g / "assets/source/audio"
            src.mkdir(parents=True)
            (src / "sfx.json").write_text(json.dumps({"_note": "x", "blip": {"freq": 880, "decay": 0.05}}))
            stale = g / "assets/audio/sfx/old.wav"
            stale.parent.mkdir(parents=True)
            stale.write_bytes(b"")
            sk.build(g)
            with wave.open(str(g / "assets/audio/sfx/blip.wav")) as w:
                self.assertEqual((w.getnchannels(), w.getframerate(), w.getsampwidth()), (1, sk.RATE, 2))
            self.assertFalse(stale.exists())
            self.assertIsNone(sk.wav_loop(g / "assets/audio/sfx/blip.wav"))
            self.assertTrue((g / "production/audio/review.png").exists())

    def test_music_wav_carries_a_loop(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "m.wav"
            sk.write_wav(f, [0.1] * 1000, loop=True)
            self.assertEqual(sk.wav_loop(f), (0, 999))
            with wave.open(str(f)) as w:   # still a valid WAV
                self.assertEqual(w.getnframes(), 1000)

    def _sample_dir(self, d):
        sd = Path(d) / "samples"
        sd.mkdir()
        sk.write_wav(sd / "tone.wav", [0.5 * ((i // 20) % 2 * 2 - 1) for i in range(2205)])
        return sd

    def test_sample_layer_pitch_trim_and_delay(self):
        with tempfile.TemporaryDirectory() as d:
            sk.SAMPLE_DIR = self._sample_dir(d)
            base = sk.render_layer({"sample": "tone"})
            self.assertEqual(len(base), 2205)
            self.assertEqual(len(sk.render_layer({"sample": "tone", "pitch": 2.0})), 1102)   # faster = shorter
            self.assertEqual(len(sk.render_layer({"sample": "tone", "length": 0.05, "delay": 0.01})), 220 + 1102)
            with self.assertRaises(sk.AudioError):
                sk.render_layer({"sample": "missing"})

    def test_sample_leading_silence_is_trimmed(self):
        with tempfile.TemporaryDirectory() as d:
            sd = Path(d) / "samples"
            sd.mkdir()
            sk.write_wav(sd / "late.wav", [0.0] * 1000 + [0.5, -0.5] * 500)
            sk.SAMPLE_DIR = sd
            self.assertEqual(len(sk.render_layer({"sample": "late"})), 1000)
            self.assertGreater(abs(sk.render_layer({"sample": "late", "attack": 0.0001})[1]), 0.1)

    def test_reverb_adds_a_tail(self):
        with tempfile.TemporaryDirectory() as d:
            sk.SAMPLE_DIR = self._sample_dir(d)
            dry = sk.render_sfx({"sample": "tone"})
            wet = sk.render_sfx({"layers": [{"sample": "tone"}], "reverb": {"mix": 0.3, "size": 0.5}})
            self.assertGreater(len(wet), len(dry))
            self.assertGreater(max(abs(v) for v in wet[len(dry):]), 0.001)

    def test_drive_raises_loudness_not_peak(self):
        spec = {"wave": "noise", "freq": 3000, "decay": 0.3, "volume": 0.6, "seed": 3}
        dry = sk.render_sfx(spec)
        hot = sk.render_sfx(dict(spec, drive=3.0))
        self.assertAlmostEqual(max(abs(v) for v in hot), 0.6, places=3)
        self.assertGreater(sk.stats(hot)["rms"], sk.stats(dry)["rms"] * 1.3)

    def test_bad_spec_is_an_audio_error(self):
        with self.assertRaises(sk.AudioError):
            sk.render_sfx({"wave": "pluck"})
        with self.assertRaises(sk.AudioError):
            sk.render_sfx({"freq": 0})


if __name__ == "__main__":
    unittest.main()
