import os
import shutil

# pasta onde estão os arquivos
pasta_origem = 'arquivos'

# pasta destino
pasta_destino = 'organizados'

# cria a pasta destino se não existir
os.makedirs(pasta_destino, exist_ok=True)

# listar arquivos
arquivos = os.listdir(pasta_origem)

# percorrer arquivos
for i, nome_arquivo in enumerate(arquivos, start=1):
    caminho_antigo = os.path.join(pasta_origem, nome_arquivo)

    # novo nome
    novo_nome = f'documento_{i}.txt'
    caminho_novo = os.path.join(pasta_destino, novo_nome)

    # mover e renomear
    shutil.move(caminho_antigo, caminho_novo)

    print(f'{nome_arquivo} → {novo_nome}')