from marshmallow import Schema, fields


class TaskSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    description = fields.Str()
    completed = fields.Bool()
    created_at = fields.DateTime(dump_only=True)
    user_id = fields.Int(dump_only=True)


task_schema = TaskSchema()
tasks_schema = TaskSchema(many=True)