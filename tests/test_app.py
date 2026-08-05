import io
import unittest

from app import app, decode_text


class DecodeTextTests(unittest.TestCase):
    def test_decodes_utf8(self):
        text, encoding = decode_text("繁體中文".encode("utf-8"))
        self.assertEqual(text, "繁體中文")
        self.assertIsNotNone(encoding)

    def test_decodes_big5(self):
        text, encoding = decode_text("編碼測試".encode("big5"))
        self.assertEqual(text, "編碼測試")
        self.assertIsNotNone(encoding)


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_requires_file(self):
        response = self.client.post("/", data={})
        self.assertEqual(response.status_code, 400)

    def test_returns_utf8_download(self):
        response = self.client.post(
            "/",
            data={"file": (io.BytesIO("測試".encode("big5")), "legacy.txt")},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode("utf-8"), "測試")
        self.assertIn("attachment", response.headers["Content-Disposition"])


if __name__ == "__main__":
    unittest.main()
