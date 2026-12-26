
# Dockerized Python Web Application

A lightweight Python web application containerized using Docker, demonstrating container deployment, HTTP request handling, image versioning, security best practices, and regression testing.

**Project 3 | Cloud Engineering Hands-on Portfolio**

## Project Overview

This project demonstrates how to develop a simple Python web server, package it into a Docker image, run it inside an isolated container, and validate application behavior using HTTP requests.

The application supports:
- HTTP GET and HEAD requests
- Homepage routing
- HTTP 200 OK responses for valid URLs
- HTTP 404 Not Found responses for invalid URLs
- Docker image versioning
- Application testing and troubleshooting

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Web application development |
| Docker | Application containerization |
| Alpine Linux | Lightweight Python base image |
| HTTP | Client-server communication |
| curl | HTTP endpoint testing |
| Ubuntu / WSL2 | Local Docker development environment |
| GitHub | Source code management and documentation |

## Application Architecture

```text
User / Browser / curl
        |
        | HTTP Request
        v
127.0.0.1:5002
        |
        | Docker Port Mapping
        v
Docker Container
        |
        | Port 5000
        v
Python HTTP Server
        |
        +---- GET / ----------> 200 OK + HTML
        |
        +---- HEAD / ---------> 200 OK
        |
        +---- Invalid URL ----> 404 Not Found
```

## Project Structure

```text
dockerized-python-web-app/
├── README.md
├── Dockerfile
├── app/
│   └── app.py
└── assets/
    ├── 01-docker-image-versions.png
    ├── 02-http-200-test.png
    └── 03-http-404-test.png
```

## Dockerfile

The application uses the official Python Alpine image and runs under a non-root user.

```dockerfile
FROM python:3.13-alpine

WORKDIR /app

COPY --chown=10001:10001 app/app.py ./app.py

USER 10001:10001

EXPOSE 5000

CMD ["python3", "-B", "app.py"]
```

### Security Features

- Runs the Python application as non-root user `10001`.
- Uses a lightweight Alpine-based Python image.
- Supports dropping Linux capabilities during container execution.
- Prevents privilege escalation using `no-new-privileges`.
- Supports a read-only container filesystem.
- Uses localhost-only port binding during local testing.

## Build the Docker Image

From the repository root:

```bash
sudo docker build -t gk-python-app:1.2 .
```

## Run the Application

```bash
sudo docker run -d \
  --name gk-python-v1-2-test \
  --cap-drop=ALL \
  --security-opt=no-new-privileges:true \
  --read-only \
  -p 127.0.0.1:5002:5000 \
  gk-python-app:1.2
```

Open the application at:

http://127.0.0.1:5002/

## Application Versioning

| Version | Improvement |
|---|---|
| v1.0 | Initial Python web application and Docker deployment |
| v1.1 | Added HTTP HEAD request handling |
| v1.2 | Added URL validation and HTTP 404 error handling |

The repository contains the final application source for v1.2. Earlier versions were built and tested locally as separate Docker image tags.

## HTTP Testing

### Test 1 — Homepage GET Request

```bash
curl -i http://127.0.0.1:5002/
```

Expected response: `HTTP/1.0 200 OK`

### Test 2 — Homepage HEAD Request

```bash
curl -I http://127.0.0.1:5002/
```

Expected response: `HTTP/1.0 200 OK`

### Test 3 — Invalid URL

```bash
curl -I http://127.0.0.1:5002/does-not-exist
```

Expected response: `HTTP/1.0 404 Not Found`

### Verified Results

| Test Case | Expected Result | Actual Result |
|---|---|---|
| GET homepage | 200 OK | Passed |
| HEAD homepage | 200 OK | Passed |
| GET invalid URL | 404 Not Found | Passed |
| HEAD invalid URL | 404 Not Found | Passed |

## Testing Screenshots

### Docker Image Versioning

![Docker Image Versions](assets/01-docker-image-versions.png)

### HTTP 200 OK Test

![HTTP 200 Test](assets/02-http-200-test.png)

### HTTP 404 Not Found Test

![HTTP 404 Test](assets/03-http-404-test.png)

## Skills Learned

- Creating Dockerfiles and building custom Docker images
- Understanding containers, images, and port mapping
- Running applications as non-root users
- Configuring container security restrictions
- Handling HTTP GET and HEAD requests
- Implementing HTTP routing and error handling
- Testing application endpoints using curl
- Using Docker image tags for version management
- Performing regression testing
- Publishing technical projects on GitHub

## Future Improvements

- Add automated unit tests.
- Implement a Docker health check.
- Add structured application logging.
- Configure a CI pipeline with GitHub Actions.
- Deploy the application to a cloud environment.

## Author

**Ganesh Kumar S.**

Cloud Engineering | Linux | Docker | Networking | AWS Learning

[GitHub Profile](https://github.com/Ganeshaff)

[LinkedIn](https://www.linkedin.com/in/ganesh-kumar-s-92637627b/)
