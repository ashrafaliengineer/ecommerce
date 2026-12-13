import React, { useState } from "react";
import { Typography, TextField, Button, Box, Container } from "@mui/material";
import AuthPage from "./AuthPage";
import { BACKEND_URL } from "../../constants";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");

  //@ts-ignore
  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const credentials = new URLSearchParams();
      credentials.append("username", email);
      credentials.append("password", password);

      const response = await fetch(`${BACKEND_URL}/token`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: credentials,
      });

      if (!response.ok) {
        const body = await response.json().catch(() => null);
        throw new Error(body?.detail || "Login failed");
      }

      const data = await response.json();
      localStorage.setItem("accessToken", data.access_token);
      setMessage("Login successful");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Login failed");
    }
  };

  return (
    <AuthPage>
      <Container maxWidth="xs">
        <Box
          sx={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            mt: 4,
          }}
        >
          <Typography component="h1" variant="h5">
            Login
          </Typography>
          <Box component="form" onSubmit={handleSubmit} sx={{ mt: 1 }}>
            <TextField
              margin="normal"
              required
              fullWidth
              id="email"
              label="Email Address"
              name="email"
              autoComplete="email"
              autoFocus
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
            <TextField
              margin="normal"
              required
              fullWidth
              name="password"
              label="Password"
              type="password"
              id="password"
              autoComplete="current-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
            {message && (
              <Typography sx={{ mt: 2 }} role="alert">
                {message}
              </Typography>
            )}
            <Button
              type="submit"
              fullWidth
              variant="contained"
              sx={{ mt: 3, mb: 2 }}
            >
              Login
            </Button>
          </Box>
        </Box>
      </Container>
    </AuthPage>
  );
}
