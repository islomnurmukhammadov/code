from django.test import TestCase
from database.serializers import DirSerializer,FileSerializer,CodeSerializer
from database.models import Dir,File,Code
class TestDirSerializer(TestCase):
    def setUp(self) -> None:
        self.dir=Dir.objects.create(name="Python")
    def test_dir_serializer(self):
        serializer=DirSerializer(self.dir).data

        self.assertIsNotNone(serializer['id'])
        self.assertEqual(serializer['name'],"Python")

class TestFileSerializer(TestCase):
    def setUp(self) -> None:
        self.dir=Dir.objects.create(name="Python")
        self.file=File.objects.create(dir=self.dir, name="main.py", code_type="py")
    def test_file_serializer(self):
        serializer=FileSerializer(self.file).data

        self.assertIsNotNone(serializer['id'])
        self.assertEqual(serializer['name'],"main.py")
        self.assertEqual(serializer['dir'],self.dir.id)

class TestCodeSerializer(TestCase):
    def setUp(self) -> None:
        self.dir=Dir.objects.create(name="Python")
        self.file=File.objects.create(dir=self.dir, name="main.py", code_type="py")
        self.code=Code.objects.create(file=self.file, code="print(\"Hello, World!\")")

    def test_code_serializer(self):
        serializer=CodeSerializer(self.code).data

        self.assertIsNotNone(serializer['id'])
        self.assertEqual(serializer["code"],"print(\"Hello, World!\")")
        self.assertEqual(serializer["file"],self.file.id)