VERSION = "2.1.0"
PROJECT_NAME = "BCNOFNe v2"

def get_version():
    return VERSION

def get_project_name():
    return PROJECT_NAME

def get_full_version_string():
    return f"{PROJECT_NAME} (version: {VERSION})"

if __name__ == "__main__":
    print(get_full_version_string())
