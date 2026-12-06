from django.test import TestCase,Client
from database.views import DirViewSet,FileViewSet,CodeViewSet
from database.models import Dir,File,Code
class TestDirViewSet(TestCase):
    def setUp(self) -> None:
        self.client=Client()
        self.dir=Dir.objects.create(name="Python")
    def test_dir_get(self):
        response=self.client.get("/api/dir/")
        data=response.json()

        self.assertEqual(response.status_code,200)
        self.assertIsNotNone(data[0]["id"])
        self.assertEqual(data[0]["name"],"Python")

    def test_dir_post(self):
        response=self.client.post("/api/dir/",{"name":"CCode"})

        data=response.json()

        self.assertEqual(response.status_code,201)
        self.assertIsNotNone(data['id'])
        self.assertEqual(data["name"],"CCode")

    def test_dir_patch(self):
        response=self.client.patch("/api/dir/1/",{"name":"Python 2"},content_type="application/json")
        data=response.json()
        self.assertEqual(response.status_code,200)
        self.assertEqual(data["id"],self.dir.id)
        self.assertEqual(data["name"],"Python 2")

    def test_dir_delete(self):
        response=self.client.delete("/api/dir/1/")


        self.assertEqual(response.status_code, 204)

class TestFileViewSet(TestCase):
    def setUp(self) -> None:
        self.client=Client()
        self.dir=Dir.objects.create(name="Python")
        self.file=File.objects.create(dir=self.dir, name="main.py", code_type="py")

    def test_file_get(self):
        response=self.client.get("/api/file/")
        data=response.json()

        self.assertIsNotNone(data[0]["id"])
        self.assertIsNotNone(data[0]["dir"])
        self.assertEqual(data[0]["name"],"main.py")

    def test_file_post(self):
        response=self.client.post("/api/file/", {"name":"second.py", "dir":1}, content_type="application/json")
        data=response.json()
        self.assertEqual(response.status_code,201)

        self.assertIsNotNone(data["id"])
        self.assertIsNotNone(data["dir"])
        self.assertEqual(data["name"], "second.py")
        self.assertEqual(data["code_type"], "py")

    def test_file_patch(self):
        response=self.client.patch("/api/file/1/", data={"name":"bot.py"}, content_type="application/json")

        data=response.json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["name"], "bot.py")

    def test_file_delete(self):
        response=self.client.delete("/api/file/1/")

        self.assertEqual(response.status_code, 204)

class TestCodeViewSet(TestCase):
    def setUp(self) -> None:
        self.client = Client()
        self.dir = Dir.objects.create(name="Python")
        self.file = File.objects.create(dir=self.dir, name="main.py", code_type="py")
        self.code=Code.objects.create(file=self.file, code="print(\"Hello, World!\")")

    def test_code_get(self):
        response=self.client.get("/api/code/1/")
        data=response.json()

        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(data["id"])
        self.assertEqual(data["code"],"print(\"Hello, World!\")")

    def test_code_post(self):
        response=self.client.post("/api/code/", {"file":f"{self.file.id}","code":"print(\"Hello, World!\")"}, content_type="application/json")
        data=response.json()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(data["code"],"print(\"Hello, World!\")")

    def test_code_patch(self):
        response=self.client.patch("/api/code/1/", {"code":"print(\"Hello, New Coder!\")"}, content_type="application/json")

        data=response.json()

        self.assertEqual(response.status_code,200)
        self.assertEqual(data["code"],"print(\"Hello, New Coder!\")")

    def test_code_delete(self):
        response=self.client.delete("/api/code/1/")

        self.assertEqual(response.status_code,204)