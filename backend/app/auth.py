from fastapi.security import HTTPBasicCredentials

def verify_credentials(credentials: HTTPBasicCredentials):
    # Replace with secure credential storage
    return credentials.username == "admin" and credentials.password == "password"
