from tortoise import fields
from tortoise.models import Model

class Todo(Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    completed = fields.BooleanField(default=False)
