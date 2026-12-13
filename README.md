# Ashraf Store

A React and FastAPI e-commerce application with PostgreSQL.

## Local setup

```powershell
Copy-Item .env.example .env
# Replace every example secret before starting
docker compose up --build
```

The application is available through Nginx at `http://localhost`; the API is at `http://localhost/api/docs`.

## Frontend only

```powershell
cd frontend
npm ci
npm start
```

Set `REACT_APP_BACKEND_URL` to `/api` or to the deployed API URL.

## Deployment

1. Configure DNS and TLS for the server.
2. Copy `.env.example` to `.env` and set strong values.
3. Add Docker Hub credentials as GitHub Actions secrets:
   - `DOCKER_HUB_USERNAME`
   - `DOCKER_HUB_PASSWORD`
4. Push to `main` to build and publish the frontend, backend, and nginx images.
5. Run `docker compose up -d` on the server.

For a separate frontend deployment on Vercel, set `REACT_APP_BACKEND_URL` to the public FastAPI URL and enable CORS with that exact frontend origin.

## License
This project is licensed under the [MIT License](LICENSE).