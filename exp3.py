def count_file_content(filename):
    with open(filename, 'r') as file:
        content = file.read()
        lines = content.split('\n')
        words = content.split()
        characters = len(content)
        
        num_lines = len(lines)
        num_words = len(words)
        num_chars = characters
        
        print(f"File: {filename}")
        print(f"Lines: {num_lines}")
        print(f"Words: {num_words}")
        print(f"Characters: {num_chars}")
        
        return num_lines, num_words, num_chars

filename = "my_data/sample_data.txt"
count_file_content(filename)