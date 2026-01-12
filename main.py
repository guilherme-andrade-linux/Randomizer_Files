import os
import random as r
import re

def change_name():
    """
    Analiza os ficheiros no diretório /files e muda aleatoriamente 
    os números iniciais dos nomes dos ficheiros (ex: 01-a.txt -> 03-a.txt)
    """
    # Diretório dos ficheiros
    files_dir = os.path.join(os.path.dirname(__file__), 'files')
    
    if not os.path.exists(files_dir):
        print(f"Erro: O diretório {files_dir} não existe!")
        return
    
    # Obter todos os ficheiros do diretório
    all_files = os.listdir(files_dir)
    
    # Filtrar apenas ficheiros que começam com dois dígitos
    pattern = re.compile(r'^(\d{2})(.+)$')
    matching_files = []
    
    for filename in all_files:
        match = pattern.match(filename)
        if match:
            number = match.group(1)  # Os dois dígitos
            rest = match.group(2)     # O resto do nome
            matching_files.append({
                'original': filename,
                'number': number,
                'rest': rest
            })
    
    if not matching_files:
        print("Nenhum ficheiro encontrado com o padrão XX-*.txt")
        return
    
    print(f"Encontrados {len(matching_files)} ficheiros:")
    for f in matching_files:
        print(f"  - {f['original']}")
    
    # Extrair todos os números atuais
    current_numbers = [f['number'] for f in matching_files]
    
    # Embaralhar os números aleatoriamente
    shuffled_numbers = current_numbers.copy()
    r.shuffle(shuffled_numbers)
    
    # Garantir que pelo menos um número mudou (se possível)
    max_attempts = 100
    attempts = 0
    while shuffled_numbers == current_numbers and len(current_numbers) > 1 and attempts < max_attempts:
        r.shuffle(shuffled_numbers)
        attempts += 1
    
    # Criar mapeamento de renomeação
    rename_map = []
    for i, file_info in enumerate(matching_files):
        old_name = file_info['original']
        new_name = shuffled_numbers[i] + file_info['rest']
        rename_map.append({
            'old': old_name,
            'new': new_name
        })
    
    print("\nMudanças a serem feitas:")
    for mapping in rename_map:
        print(f"  {mapping['old']} -> {mapping['new']}")
    
    # Renomear ficheiros usando nomes temporários para evitar conflitos
    temp_names = []
    
    # Passo 1: Renomear todos para nomes temporários
    for i, mapping in enumerate(rename_map):
        old_path = os.path.join(files_dir, mapping['old'])
        temp_name = f"__temp_{i}__" + mapping['new']
        temp_path = os.path.join(files_dir, temp_name)
        
        try:
            os.rename(old_path, temp_path)
            temp_names.append({'temp': temp_name, 'final': mapping['new']})
        except Exception as e:
            print(f"Erro ao renomear {mapping['old']}: {e}")
            return
    
    # Passo 2: Renomear dos nomes temporários para os nomes finais
    for temp_info in temp_names:
        temp_path = os.path.join(files_dir, temp_info['temp'])
        final_path = os.path.join(files_dir, temp_info['final'])
        
        try:
            os.rename(temp_path, final_path)
        except Exception as e:
            print(f"Erro ao renomear {temp_info['temp']}: {e}")
            return
    
    print("\n Renomeação concluída com sucesso!")


if __name__ == "__main__":
    change_name()
