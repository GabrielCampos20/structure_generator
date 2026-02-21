import os
import argparse

def generate_tree(root_dir, prefix='', is_last=True, depth=0, max_depth=None, ignore_dirs=None):
    """
    Gera a representação em árvore de um diretório
    """
    if ignore_dirs is None:
        ignore_dirs = set()
    
    # Cabeçalho para a raiz
    if depth == 0:
        yield os.path.basename(root_dir.rstrip(os.sep)) + '/'
    
    try:
        items = sorted(os.listdir(root_dir))
    except (PermissionError, FileNotFoundError):
        yield prefix + "└── [PERMISSION DENIED]"
        return
    
    # Filtra itens ocultos e diretórios ignorados
    items = [
        item for item in items
        if not item.startswith('.') 
        and item not in ignore_dirs
        and not item.endswith(('~', '.tmp'))
    ]
    
    # Ordena diretórios primeiro, depois arquivos
    items.sort(key=lambda x: (not os.path.isdir(os.path.join(root_dir, x)), x.lower()))
    
    for i, item in enumerate(items):
        is_last_item = (i == len(items) - 1)
        path = os.path.join(root_dir, item)
        
        # Prefijo para o item atual
        connector = '└── ' if is_last_item else '├── '
        indent = '    ' if is_last else '│   '
        current_prefix = prefix + indent if depth > 0 else prefix
        
        # Linha do item atual
        display_name = item
        is_directory = os.path.isdir(path)
        
        if is_directory:
            display_name += '/'
            
        yield current_prefix + connector + display_name
        
        # Recursão para subdiretórios (com controle de profundidade)
        if is_directory and (max_depth is None or depth < max_depth):
            new_prefix = prefix + indent
            yield from generate_tree(
                path, 
                new_prefix, 
                is_last_item,
                depth + 1,
                max_depth,
                ignore_dirs
            )

def save_tree_to_file(root_path, output_file='structure.txt', **kwargs):
    """
    Salva a árvore de diretórios em um arquivo
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in generate_tree(root_path, **kwargs):
            f.write(line + '\n')
    return os.path.abspath(output_file)

if __name__ == '__main__':
    # Diretórios comuns para ignorar
    DEFAULT_IGNORE = {
        'node_modules', '.git', '.vscode', '__pycache__', 
        'vendor', 'dist', 'build', 'target', 'bin', 'obj',
        'package-lock.json', 'yarn.lock', '.DS_Store'
    }
    
    parser = argparse.ArgumentParser(description='Gera estrutura de diretórios em formato de árvore')
    parser.add_argument('root_dir', help='Diretório raiz para gerar a estrutura')
    parser.add_argument('-o', '--output', default='structure.txt', help='Arquivo de saída (padrão: structure.txt)')
    parser.add_argument('-i', '--ignore', nargs='+', default=[], help='Diretórios adicionais para ignorar')
    parser.add_argument('-d', '--depth', type=int, default=6, help='Profundidade máxima de recursão (padrão: 6)')
    
    args = parser.parse_args()
    
    if not os.path.isdir(args.root_dir):
        print(f"Erro: O diretório '{args.root_dir}' não existe!")
        exit(1)
    
    # Combina ignore padrão com argumentos do usuário
    ignore_dirs = DEFAULT_IGNORE.union(args.ignore)
    
    output_path = save_tree_to_file(
        root_path=args.root_dir,
        output_file=args.output,
        ignore_dirs=ignore_dirs,
        max_depth=args.depth
    )
    
    print(f"Estrutura gerada com sucesso! Salvo em: {output_path}")
    print(f"Diretórios ignorados: {', '.join(sorted(ignore_dirs))}")