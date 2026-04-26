import unittest
from app import app

class TestQuiz(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_correct_answers(self):
        response = self.client.post('/submit',
            json={"1": "A", "2": "C", "3": "B", "4": "B", "5": "C"},
            content_type='application/json')
        data = response.get_json()
        self.assertEqual(data['score'], 5)
        self.assertEqual(data['percentage'], 100.0)

    def test_wrong_answers(self):
        response = self.client.post('/submit',
            json={"1": "B", "2": "A", "3": "D", "4": "C", "5": "A"},
            content_type='application/json')
        data = response.get_json()
        self.assertEqual(data['score'], 0)

    def test_partial_answers(self):
        response = self.client.post('/submit',
            json={"1": "A", "2": "C", "3": "D", "4": "A", "5": "A"},
            content_type='application/json')
        data = response.get_json()
        self.assertEqual(data['score'], 2)

if __name__ == '__main__':
    unittest.main()
