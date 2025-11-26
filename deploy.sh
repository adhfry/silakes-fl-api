#!/bin/bash
# Script untuk update aplikasi di VPS

echo "🚀 Memulai deployment..."

# Pull changes dari GitHub
echo "📥 Pulling latest changes from GitHub..."
git pull origin main

# Stop container yang sedang berjalan
echo "🛑 Stopping existing container..."
docker-compose down

# Rebuild image
echo "🔨 Building new Docker image..."
docker-compose build

# Start container
echo "▶️  Starting container..."
docker-compose up -d

# Show logs
echo "📋 Checking logs..."
sleep 3
docker-compose logs --tail 50

# Health check
echo "🏥 Running health check..."
sleep 2
curl http://localhost:5050/health

echo "✅ Deployment complete!"
echo "📊 Container status:"
docker-compose ps
