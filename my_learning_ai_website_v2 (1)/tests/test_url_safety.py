import unittest

from url_safety import normalize_youtube_url, validate_public_url


class PublicURLTests(unittest.TestCase):
    def test_accepts_public_https_url(self):
        self.assertEqual(validate_public_url("https://example.com/course"), "https://example.com/course")

    def test_accepts_youtube_watch_and_short_urls(self):
        watch = validate_public_url("https://www.youtube.com/watch?v=9hE5-98ZeCg&t=30s")
        short = validate_public_url("https://youtu.be/9hE5-98ZeCg")
        expected = "https://www.youtube.com/watch?v=9hE5-98ZeCg"
        self.assertEqual(normalize_youtube_url(watch), expected)
        self.assertEqual(normalize_youtube_url(short), expected)

    def test_non_youtube_url_returns_none(self):
        url = validate_public_url("https://example.com/article")
        self.assertIsNone(normalize_youtube_url(url))

    def test_rejects_private_or_invalid_targets(self):
        blocked = [
            "http://example.com/",
            "https://localhost/",
            "https://127.0.0.1/",
            "https://[::1]/",
            "https://192.168.1.2/",
            "https://router.local/",
            "https://example.com:8443/",
            "https://user:pass@example.com/",
        ]
        for url in blocked:
            with self.subTest(url=url), self.assertRaises(ValueError):
                validate_public_url(url)

    def test_rejects_malformed_youtube_id(self):
        with self.assertRaises(ValueError):
            normalize_youtube_url("https://www.youtube.com/watch?v=not-a-video-id")


if __name__ == "__main__":
    unittest.main()
