#!/bin/bash

# Nome da imagem e do container Docker
IMAGE_NAME="album-pets"
CONTAINER_NAME="album-pets-rodando"
PORT=8000

echo "🐾 Iniciando a automação do Álbum de Pets... 🐾"

# 1. Garante que as pastas locais necessárias existam antes de rodar o container
echo "📁 Verificando estrutura de diretórios..."
mkdir -p static/uploads templates

# 2. Derruba o container antigo se ele já estiver rodando (evita conflito de portas)
if [ "$(docker ps -aq -f name=^${CONTAINER_NAME}$)" ]; then
    echo "🛑 Parando e removendo container antigo existente..."
    docker rm -f $CONTAINER_NAME
fi

# 3. Constrói a imagem Docker mais recente
echo "🐳 Construindo a imagem Docker '$IMAGE_NAME'..."
docker build -t $IMAGE_NAME .

# 4. Inicia o container com persistência de dados (Volume mapeando o caminho absoluto atual)
echo "🚀 Iniciando o container na porta $PORT..."
docker run -d \
  -p ${PORT}:8000 \
  -v "$(pwd)/static/uploads:/app/static/uploads" \
  --name $CONTAINER_NAME \
  --restart unless-stopped \
  $IMAGE_NAME

# 5. Sucesso!
echo "--------------------------------------------------"
echo "✅ Tudo pronto! O álbum de fotos está online."
echo "👉 Acesse: http://localhost:$PORT"
echo "--------------------------------------------------"
