# Examen CI/CD - Daniel Aranda

Aplicacion Flask desplegada en MORIA mediante Docker Compose.

## Infraestructura

- VPS OVHcloud: MORIA
- Proxy inverso: Caddy
- Certificado TLS: Let's Encrypt
- Aplicacion: Flask y Gunicorn
- Registry: GitHub Container Registry

## Aplicacion

https://app.brokenpc.es/

## Healthcheck

https://app.brokenpc.es/health

## Despliegue manual

docker compose up -d --build
