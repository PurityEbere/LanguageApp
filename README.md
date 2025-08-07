

# The Roots Backend API

Welcome to **The Roots Backend API**, the core of our language learning platform. This service powers user authentication, course management, progress tracking, and more, all built with modern Python best practices and designed for easy deployment.

---

## 🚀 Features

- Secure user registration, login, and email verification
- RESTful endpoints for courses, languages, and user progress
- JWT-based authentication and authorization
- PostgreSQL database (via Docker)
- Email notifications using Mailtrap
- Fully containerized with Docker & Docker Compose
- Modular, scalable project structure

---

## 🛠️ Getting Started

### Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [Docker & Docker Compose](https://docs.docker.com/get-docker/)
- [Mailtrap](https://mailtrap.io/) account (for email testing)

### Environment Variables

Create a `.env` file in the project root with the following variables (see `.env.example` if available):

```env
MAILTRAP_HOST=smtp.mailtrap.io
MAILTRAP_PORT=2525
MAILTRAP_USER=your_mailtrap_username
MAILTRAP_PASS=your_mailtrap_password
SECRET_KEY=your_secret_key
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/roots_db
```

---

### Running with Docker

1. **Build and start the containers:**

   ```sh
   docker-compose up --build
   ```

2. The API will be available at [http://localhost:8000](http://localhost:8000)

3. Docs available at [http://localhost:8000/docs](http://localhost:8000/docs)

---

### Running Locally (without Docker)

1. **Install dependencies:**

   ```sh
   pip install -r requirements.txt
   ```

2. **Set up PostgreSQL** and update your `DATABASE_URL` in `.env` accordingly.

3. **Start the server:**

   ```sh
   uvicorn app.main:app --reload
   ```

---

## ✉️ Email Verification

The project uses [Mailtrap](https://mailtrap.io/) for safe email testing. When a user registers, a verification email is sent. Make sure your Mailtrap credentials are set in `.env`.

---

## 📁 Project Structure

```text
app/
  api/         # API routes
  core/        # Config, security, constants
  db/          # Database models and session
  domains/     # Business logic for each domain
  utils/       # Utility functions (emails, time, etc)
tests/         # Pytest-based tests
```

---

## 🤝 Contributing

Pull requests are welcome! Please open an issue first to discuss major changes. Contributions, bug reports, and feature requests are appreciated.

---

## 📝 License

MIT
