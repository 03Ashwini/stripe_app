# Stripe App Django Project

## Overview
This is a Django-based web application demonstrating a simple product purchase flow using **Stripe (test mode)**.  
Users can:

- View a list of 3 fixed products on a single page.
- Enter quantities and click **Buy**.
- Complete Stripe payment (test mode).
- See the paid order displayed on the same page.

## Tech Stack
- Python 3.10
- Django 4.x / Django REST Framework
- PostgreSQL
- Stripe API (test mode)
- Gunicorn (for production-ready server)
- Docker (optional)

## Features
- Single-page purchase flow with Stripe checkout.
- Prevents double charges and duplicate form submissions.
- Stripe keys and DB credentials handled via `.env` (not included in repo).
- Optional Docker setup for local development.

## Assumptions & Choices
- Single-page checkout for simplicity.
- Stripe **Payment Intents** used for flexibility.
- Postgres is the database; Docker can be used but local Postgres is also supported.
- No user authentication implemented (optional bonus).
- Bootstrap used for basic styling (optional).

## Setup Instructions

### 1. Environment Variables
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
