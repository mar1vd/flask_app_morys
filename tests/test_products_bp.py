import unittest
from app import create_app

class ProductTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_products_list(self):
        """Перевірка відображення сторінки продуктів."""
        response = self.client.get("/products/")
        self.assertEqual(response.status_code, 200)

        html = response.data.decode("utf-8")
        self.assertIn("Молоко", html)
        self.assertIn("Хліб", html)
        self.assertIn("Яблука", html)

if __name__ == "__main__":
    unittest.main()
