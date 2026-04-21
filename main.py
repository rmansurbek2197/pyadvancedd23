class VersionedSchemaRegistry:
    def __init__(self):
        self.schemas = {}
        self.versions = {}

    def register_schema(self, name, schema, version):
        if name not in self.schemas:
            self.schemas[name] = {}
        self.schemas[name][version] = schema
        self.versions[name] = version

    def get_schema(self, name, version=None):
        if version is None:
            version = self.versions.get(name)
        return self.schemas[name].get(version)

    def get_all_schemas(self, name):
        return self.schemas.get(name)

    def get_latest_version(self, name):
        return self.versions.get(name)

    def update_schema(self, name, schema, version):
        if name not in self.schemas:
            self.schemas[name] = {}
        self.schemas[name][version] = schema
        self.versions[name] = version

    def delete_schema(self, name, version):
        if name in self.schemas and version in self.schemas[name]:
            del self.schemas[name][version]

    def get_schema_history(self, name):
        return self.schemas.get(name)

class SchemaVersionError(Exception):
    pass

class Schema:
    def __init__(self, name, fields):
        self.name = name
        self.fields = fields

class Field:
    def __init__(self, name, type):
        self.name = name
        self.type = type

registry = VersionedSchemaRegistry()
schema1 = Schema("user", [Field("id", "int"), Field("name", "string")])
registry.register_schema("user", schema1, 1)
print(registry.get_schema("user"))
print(registry.get_all_schemas("user"))
print(registry.get_latest_version("user"))
registry.update_schema("user", schema1, 2)
print(registry.get_schema_history("user"))
registry.delete_schema("user", 1)
print(registry.get_schema_history("user"))