import threading
import unittest
import urllib.request

from server import HTTPServer, Handler


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_root_returns_hello(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/") as res:
            self.assertEqual(res.status, 200)
            self.assertEqual(res.read(), b"Hello, world!")

    def test_unknown_path_returns_404(self):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{self.port}/nope")
        except urllib.error.HTTPError as err:
            self.assertEqual(err.code, 404)
        else:
            self.fail("expected 404")


if __name__ == "__main__":
    unittest.main()
