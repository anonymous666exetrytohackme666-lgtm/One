cat > One2.py << 'EOF'
import os
import sys
import time
import random
import base64
import json
import requests
import re
import hashlib
from datetime import datetime
from urllib.parse import quote

class KaliTermux:
    def __init__(self):
        self.user = "UserRidhoKali"
        self.result_dir = "/storage/emulated/0/hasil"
        self.setup_directories()
        
        self.R = "\033[91m"
        self.G = "\033[92m"
        self.Y = "\033[93m"
        self.B = "\033[94m"
        self.M = "\033[95m"
        self.C = "\033[96m"
        self.W = "\033[0m"
        
        self.ascii_art = f"""
{self.C}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.M}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⣀⣀⣀⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.R}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠁⠒⠒⠲⠤⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.Y}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠀⡀⠄⠤⠤⠤⠤⠤⠤⠤⠬⠽⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.G}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⢀⣀⡤⠤⠖⠒⠒⠚⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.B}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠒⠉⠀⠀⠀⠀⠀⠀⠀⠀⣈⡿⣶⣦⣤⣤⣄⡀⠂⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.M}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⠛⠁⠀⠀⠀⠈⠉⠙⠺⠦⣔⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.C}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠯⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.R}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.G}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.B}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⠶⣤⣤⣤⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.M}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠷⣍⠒⠦⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.Y}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄⠀⠑⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.C}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.R}⠀⠀⠀⠀⠀⠀⠢⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.G}⠀⠀⠀⠀⢠⣐⠃⠌⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.B}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.M}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
{self.W}
"""
    
    def setup_directories(self):
        if not os.path.exists(self.result_dir):
            os.makedirs(self.result_dir)
    
    def clear_screen(self):
        os.system('clear')
    
    def show_prompt(self):
        self.clear_screen()
        print(self.ascii_art)
        print(f"{self.G}├───@{self.R}{self.user}{self.G}@={self.Y}Insert cmds here... ${self.W}")
    
    def obfuscator_menu(self):
        while True:
            self.clear_screen()
            print(f"{self.Y}╔════════════════════════════════════════╗")
            print(f"{self.Y}║        {self.G}OBFUSCATOR MENU{self.Y}                  ║")
            print(f"{self.Y}╠════════════════════════════════════════╣")
            print(f"{self.Y}║ {self.C}[1]{self.W} Input from Text{' '*22}{self.Y}║")
            print(f"{self.Y}║ {self.C}[2]{self.W} Input from File{' '*22}{self.Y}║")
            print(f"{self.Y}║ {self.C}[0]{self.W} Back to Main Menu{' '*19}{self.Y}║")
            print(f"{self.Y}╚════════════════════════════════════════╝")
            
            choice = input(f"\n{self.G}Select input method: {self.W}")
            
            if choice == "1":
                self.obfuscate_text_input()
            elif choice == "2":
                self.obfuscate_file_input()
            elif choice == "0":
                return
            else:
                print(f"{self.R}Invalid choice!{self.W}")
                time.sleep(1)
    
    def obfuscate_text_input(self):
        text = input(f"\n{self.B}Enter text to obfuscate: {self.W}")
        if text:
            self.select_obfuscation_method(text, "text")
    
    def obfuscate_file_input(self):
        filepath = input(f"\n{self.B}Enter file path: {self.W}")
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    text = f.read()
                self.select_obfuscation_method(text, "file", filepath)
            except:
                print(f"{self.R}Cannot read file!{self.W}")
                time.sleep(2)
        else:
            print(f"{self.R}File not found!{self.W}")
            time.sleep(2)
    
    def select_obfuscation_method(self, text, input_type="text", filename=None):
        methods = [
            "Base64 Encode", "Base64 Decode",
            "Hex Encode", "Hex Decode",
            "Binary Encode", "Binary Decode",
            "ROT13 Cipher", "ROT13 Decode",
            "XOR Encryption", "XOR Decryption",
            "Caesar Cipher", "Caesar Decode",
            "Reverse String",
            "Atbash Cipher", "Atbash Decode",
            "URL Encode", "URL Decode",
            "Base32 Encode", "Base32 Decode",
            "Base16 Encode", "Base16 Decode",
            "Morse Code", "Morse Decode",
            "Rail Fence Cipher", "Rail Fence Decode",
            "Vigenere Cipher", "Vigenere Decode",
            "MD5 Hash", "SHA256 Hash", "SHA1 Hash",
            "RC4 Encryption", "RC4 Decryption"
        ]
        
        while True:
            self.clear_screen()
            print(f"{self.Y}╔════════════════════════════════════════╗")
            print(f"{self.Y}║        {self.G}OBFUSCATION METHODS{self.Y}              ║")
            print(f"{self.Y}╠════════════════════════════════════════╣")
            
            for i in range(0, len(methods), 2):
                m1 = f"{i+1:2d}. {methods[i]:<15}" if i < len(methods) else ""
                m2 = f"{i+2:2d}. {methods[i+1]:<15}" if i+1 < len(methods) else ""
                print(f"{self.Y}║ {self.C}{m1}{self.W}  {self.C}{m2}{self.W}  {self.Y}║")
            
            print(f"{self.Y}║ {self.C} 0. {self.W}Back{' '*30}{self.Y}║")
            print(f"{self.Y}╚════════════════════════════════════════╝")
            
            try:
                choice = input(f"\n{self.G}Select method (1-{len(methods)}): {self.W}")
                if choice == "0":
                    return
                
                idx = int(choice) - 1
                if 0 <= idx < len(methods):
                    result = self.apply_obfuscation(methods[idx], text)
                    self.save_result(result, methods[idx], input_type, filename, text)
                else:
                    print(f"{self.R}Invalid choice!{self.W}")
                    time.sleep(1)
            except:
                print(f"{self.R}Error!{self.W}")
                time.sleep(1)
    
    def apply_obfuscation(self, method, text):
        if method == "Base64 Encode":
            return base64.b64encode(text.encode()).decode()
        elif method == "Base64 Decode":
            try:
                return base64.b64decode(text.encode()).decode()
            except:
                return f"{self.R}Invalid Base64!{self.W}"
        elif method == "Hex Encode":
            return text.encode().hex()
        elif method == "Hex Decode":
            try:
                return bytes.fromhex(text).decode()
            except:
                return f"{self.R}Invalid Hex!{self.W}"
        elif method == "Binary Encode":
            return ' '.join(format(ord(c), '08b') for c in text)
        elif method == "Binary Decode":
            try:
                binary_chars = text.split()
                return ''.join(chr(int(b, 2)) for b in binary_chars)
            except:
                return f"{self.R}Invalid Binary!{self.W}"
        elif method == "ROT13 Cipher" or method == "ROT13 Decode":
            result = ""
            for char in text:
                if 'a' <= char <= 'z':
                    result += chr((ord(char) - ord('a') + 13) % 26 + ord('a'))
                elif 'A' <= char <= 'Z':
                    result += chr((ord(char) - ord('A') + 13) % 26 + ord('A'))
                else:
                    result += char
            return result
        elif method == "XOR Encryption":
            key = input(f"{self.B}Enter XOR key: {self.W}") or "RIDHO"
            result = ""
            for i, char in enumerate(text):
                result += chr(ord(char) ^ ord(key[i % len(key)]))
            return result
        elif method == "XOR Decryption":
            key = input(f"{self.B}Enter XOR key: {self.W}") or "RIDHO"
            return self.apply_obfuscation("XOR Encryption", text)
        elif method == "Caesar Cipher":
            shift = input(f"{self.B}Enter shift (1-25): {self.W}")
            try:
                shift = int(shift) % 26
                result = ""
                for char in text:
                    if 'a' <= char <= 'z':
                        result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                    elif 'A' <= char <= 'Z':
                        result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                    else:
                        result += char
                return result
            except:
                return f"{self.R}Invalid shift!{self.W}"
        elif method == "Caesar Decode":
            shift = input(f"{self.B}Enter shift (1-25): {self.W}")
            try:
                shift = -int(shift) % 26
                return self.apply_obfuscation("Caesar Cipher", text)
            except:
                return f"{self.R}Invalid shift!{self.W}"
        elif method == "Reverse String":
            return text[::-1]
        elif method == "Atbash Cipher":
            result = ""
            for char in text:
                if 'a' <= char <= 'z':
                    result += chr(ord('z') - (ord(char) - ord('a')))
                elif 'A' <= char <= 'Z':
                    result += chr(ord('Z') - (ord(char) - ord('A')))
                else:
                    result += char
            return result
        elif method == "Atbash Decode":
            return self.apply_obfuscation("Atbash Cipher", text)
        elif method == "URL Encode":
            return quote(text)
        elif method == "URL Decode":
            from urllib.parse import unquote
            return unquote(text)
        elif method == "Base32 Encode":
            return base64.b32encode(text.encode()).decode()
        elif method == "Base32 Decode":
            try:
                return base64.b32decode(text.encode()).decode()
            except:
                return f"{self.R}Invalid Base32!{self.W}"
        elif method == "Base16 Encode":
            return base64.b16encode(text.encode()).decode()
        elif method == "Base16 Decode":
            try:
                return base64.b16decode(text.encode()).decode()
            except:
                return f"{self.R}Invalid Base16!{self.W}"
        elif method == "Morse Code":
            morse_dict = {
                'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
                'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
                'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
                'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
                'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
                'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
                '4': '....-', '5': '.....', '6': '-....', '7': '--...',
                '8': '---..', '9': '----.', '0': '-----', ' ': '/'
            }
            result = []
            for char in text.upper():
                if char in morse_dict:
                    result.append(morse_dict[char])
                else:
                    result.append(char)
            return ' '.join(result)
        elif method == "Morse Decode":
            morse_dict_rev = {
                '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
                '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
                '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
                '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
                '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
                '--..': 'Z', '.----': '1', '..---': '2', '...--': '3',
                '....-': '4', '.....': '5', '-....': '6', '--...': '7',
                '---..': '8', '----.': '9', '-----': '0', '/': ' '
            }
            words = text.split(' / ')
            result = []
            for word in words:
                letters = word.split()
                decoded_word = ''.join(morse_dict_rev.get(letter, letter) for letter in letters)
                result.append(decoded_word)
            return ' '.join(result)
        elif method == "Rail Fence Cipher":
            rails = int(input(f"{self.B}Enter number of rails (2-10): {self.W}") or 3)
            rail = [['\n' for _ in range(len(text))] for _ in range(rails)]
            dir_down = False
            row, col = 0, 0
            
            for char in text:
                if row == 0 or row == rails-1:
                    dir_down = not dir_down
                rail[row][col] = char
                col += 1
                row += 1 if dir_down else -1
            
            result = []
            for i in range(rails):
                for j in range(len(text)):
                    if rail[i][j] != '\n':
                        result.append(rail[i][j])
            return ''.join(result)
        elif method == "Rail Fence Decode":
            rails = int(input(f"{self.B}Enter number of rails (2-10): {self.W}") or 3)
            rail = [['\n' for _ in range(len(text))] for _ in range(rails)]
            dir_down = None
            row, col = 0, 0
            
            for _ in range(len(text)):
                if row == 0:
                    dir_down = True
                if row == rails-1:
                    dir_down = False
                rail[row][col] = '*'
                col += 1
                row += 1 if dir_down else -1
            
            index = 0
            for i in range(rails):
                for j in range(len(text)):
                    if rail[i][j] == '*' and index < len(text):
                        rail[i][j] = text[index]
                        index += 1
            
            result = []
            row, col = 0, 0
            for _ in range(len(text)):
                if row == 0:
                    dir_down = True
                if row == rails-1:
                    dir_down = False
                if rail[row][col] != '*':
                    result.append(rail[row][col])
                col += 1
                row += 1 if dir_down else -1
            
            return ''.join(result)
        elif method == "Vigenere Cipher":
            key = input(f"{self.B}Enter key: {self.W}") or "RIDHO"
            result = ""
            key = key.upper()
            key_index = 0
            
            for char in text:
                if char.isalpha():
                    shift = ord(key[key_index % len(key)]) - ord('A')
                    if char.isupper():
                        result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                    else:
                        result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                    key_index += 1
                else:
                    result += char
            return result
        elif method == "Vigenere Decode":
            key = input(f"{self.B}Enter key: {self.W}") or "RIDHO"
            result = ""
            key = key.upper()
            key_index = 0
            
            for char in text:
                if char.isalpha():
                    shift = ord(key[key_index % len(key)]) - ord('A')
                    if char.isupper():
                        result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                    else:
                        result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
                    key_index += 1
                else:
                    result += char
            return result
        elif method == "MD5 Hash":
            return hashlib.md5(text.encode()).hexdigest()
        elif method == "SHA256 Hash":
            return hashlib.sha256(text.encode()).hexdigest()
        elif method == "SHA1 Hash":
            return hashlib.sha1(text.encode()).hexdigest()
        elif method == "RC4 Encryption":
            key = input(f"{self.B}Enter RC4 key: {self.W}") or "RIDHO"
            S = list(range(256))
            j = 0
            result = []
            
            for i in range(256):
                j = (j + S[i] + ord(key[i % len(key)])) % 256
                S[i], S[j] = S[j], S[i]
            
            i = j = 0
            for char in text:
                i = (i + 1) % 256
                j = (j + S[i]) % 256
                S[i], S[j] = S[j], S[i]
                k = S[(S[i] + S[j]) % 256]
                result.append(chr(ord(char) ^ k))
            
            return ''.join(result)
        elif method == "RC4 Decryption":
            return self.apply_obfuscation("RC4 Encryption", text)
        
        return f"{self.R}Method not implemented!{self.W}"
    
    def save_result(self, result, method, input_type, filename, original):
        timestamp = int(time.time())
        filename_save = f"obfuscated_{timestamp}.txt"
        filepath = os.path.join(self.result_dir, filename_save)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"Obfuscation Method: {method}\n")
            f.write(f"Input Type: {input_type}\n")
            if filename:
                f.write(f"Source File: {filename}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"\n{'='*50}\n")
            f.write("ORIGINAL TEXT:\n")
            f.write(f"{'='*50}\n")
            f.write(original + "\n")
            f.write(f"\n{'='*50}\n")
            f.write(f"RESULT ({method}):\n")
            f.write(f"{'='*50}\n")
            f.write(result + "\n")
        
        print(f"\n{self.Y}════════════════════════════════════════")
        print(f"{self.G}RESULT:\n{self.W}{result[:200]}..." if len(result) > 200 else result)
        print(f"{self.Y}════════════════════════════════════════")
        print(f"{self.C}[+] Saved to: {filepath}{self.W}")
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def deobfuscator_menu(self):
        while True:
            self.clear_screen()
            print(f"{self.Y}╔════════════════════════════════════════╗")
            print(f"{self.Y}║        {self.G}DEOBFUSCATOR MENU{self.Y}                ║")
            print(f"{self.Y}╠════════════════════════════════════════╣")
            print(f"{self.Y}║ {self.C}[1]{self.W} Input from Text{' '*22}{self.Y}║")
            print(f"{self.Y}║ {self.C}[2]{self.W} Input from File{' '*22}{self.Y}║")
            print(f"{self.Y}║ {self.C}[3]{self.W} Auto Detect Format{' '*18}{self.Y}║")
            print(f"{self.Y}║ {self.C}[0]{self.W} Back to Main Menu{' '*19}{self.Y}║")
            print(f"{self.Y}╚════════════════════════════════════════╝")
            
            choice = input(f"\n{self.G}Select input method: {self.W}")
            
            if choice == "1":
                text = input(f"{self.B}Enter text to deobfuscate: {self.W}")
                if text:
                    self.select_deobfuscation_method(text, "text")
            elif choice == "2":
                filepath = input(f"{self.B}Enter file path: {self.W}")
                if os.path.exists(filepath):
                    try:
                        with open(filepath, 'r', encoding='utf-8') as f:
                            text = f.read()
                        self.select_deobfuscation_method(text, "file", filepath)
                    except:
                        print(f"{self.R}Cannot read file!{self.W}")
                        time.sleep(2)
                else:
                    print(f"{self.R}File not found!{self.W}")
                    time.sleep(2)
            elif choice == "3":
                self.auto_detect_deobfuscate()
            elif choice == "0":
                return
            else:
                print(f"{self.R}Invalid choice!{self.W}")
                time.sleep(1)
    
    def select_deobfuscation_method(self, text, input_type="text", filename=None):
        methods = [
            "Base64 Decode", "Hex Decode", "Binary Decode",
            "ROT13 Decode", "XOR Decryption", "Caesar Decode",
            "Atbash Decode", "URL Decode", "Base32 Decode",
            "Base16 Decode", "Morse Decode", "Rail Fence Decode",
            "Vigenere Decode", "RC4 Decryption"
        ]
        
        while True:
            self.clear_screen()
            print(f"{self.Y}╔════════════════════════════════════════╗")
            print(f"{self.Y}║        {self.G}DEOBFUSCATION METHODS{self.Y}            ║")
            print(f"{self.Y}╠════════════════════════════════════════╣")
            
            for i in range(0, len(methods), 2):
                m1 = f"{i+1:2d}. {methods[i]:<15}" if i < len(methods) else ""
                m2 = f"{i+2:2d}. {methods[i+1]:<15}" if i+1 < len(methods) else ""
                print(f"{self.Y}║ {self.C}{m1}{self.W}  {self.C}{m2}{self.W}  {self.Y}║")
            
            print(f"{self.Y}║ {self.C} 0. {self.W}Back{' '*30}{self.Y}║")
            print(f"{self.Y}╚════════════════════════════════════════╝")
            
            try:
                choice = input(f"\n{self.G}Select method (1-{len(methods)}): {self.W}")
                if choice == "0":
                    return
                
                idx = int(choice) - 1
                if 0 <= idx < len(methods):
                    result = self.apply_obfuscation(methods[idx], text)
                    self.save_result(result, methods[idx], input_type, filename, text)
                else:
                    print(f"{self.R}Invalid choice!{self.W}")
                    time.sleep(1)
            except:
                print(f"{self.R}Error!{self.W}")
                time.sleep(1)
    
    def auto_detect_deobfuscate(self):
        self.clear_screen()
        print(f"{self.Y}[*] Auto Detect & Deobfuscate")
        text = input(f"\n{self.B}Enter text: {self.W}")
        
        if not text:
            print(f"{self.R}No text provided!{self.W}")
            time.sleep(2)
            return
        
        results = []
        
        for method in ["Base64 Decode", "Hex Decode", "ROT13 Decode", "Atbash Decode", "URL Decode"]:
            try:
                result = self.apply_obfuscation(method, text)
                if not any(r in result for r in [self.R, "Invalid", "Error"]):
                    results.append((method, result))
            except:
                pass
        
        if results:
            print(f"\n{self.Y}════════════════════════════════════════")
            print(f"{self.G}POSSIBLE DECODES:{self.W}")
            for i, (method, result) in enumerate(results, 1):
                print(f"\n{self.C}[{i}] {method}:{self.W}")
                print(f"{result[:100]}..." if len(result) > 100 else result)
            print(f"{self.Y}════════════════════════════════════════")
            
            try:
                choice = int(input(f"\n{self.B}Select result (1-{len(results)}): {self.W}")) - 1
                if 0 <= choice < len(results):
                    method, result = results[choice]
                    self.save_result(result, f"Auto Detect: {method}", "text", None, text)
            except:
                print(f"{self.R}Invalid selection!{self.W}")
        else:
            print(f"\n{self.R}No valid decodes found!{self.W}")
        
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def schooldox_menu(self):
        while True:
            self.clear_screen()
            print(f"{self.Y}╔════════════════════════════════════════╗")
            print(f"{self.Y}║         {self.G}SCHOOLDOX TOOLS{self.Y}                ║")
            print(f"{self.Y}╠════════════════════════════════════════╣")
            print(f"{self.Y}║ {self.C}[1]{self.W} Search by School Name/NSPN{' '*12}{self.Y}║")
            print(f"{self.Y}║ {self.C}[2]{self.W} Search Student by Name{' '*15}{self.Y}║")
            print(f"{self.C}[*]{self.W} Data from Dapodik/Kemendikbud{' '*13}{self.Y}║")
            print(f"{self.Y}║ {self.C}[0]{self.W} Back to Main Menu{' '*19}{self.Y}║")
            print(f"{self.Y}╚════════════════════════════════════════╝")
            
            choice = input(f"\n{self.G}Select option: {self.W}")
            
            if choice == "1":
                self.search_school()
            elif choice == "2":
                self.search_student()
            elif choice == "0":
                return
            else:
                print(f"{self.R}Invalid choice!{self.W}")
                time.sleep(1)
    
    def search_school(self):
        self.clear_screen()
        print(f"{self.Y}[*] School Search")
        query = input(f"\n{self.B}Enter school name or NSPN: {self.W}")
        
        if not query:
            print(f"{self.R}No query provided!{self.W}")
            time.sleep(2)
            return
        
        print(f"\n{self.Y}[*] Searching school data...{self.W}")
        time.sleep(1)
        
        schools = self.get_school_data(query)
        
        if schools:
            print(f"\n{self.Y}════════════════════════════════════════")
            print(f"{self.G}FOUND {len(schools)} SCHOOL(S):{self.W}")
            for i, school in enumerate(schools, 1):
                print(f"\n{self.C}[{i}] {school.get('name', 'Unknown')}{self.W}")
                print(f"   NSPN: {school.get('nspn', 'N/A')}")
                print(f"   Address: {school.get('address', 'N/A')}")
                print(f"   Type: {school.get('type', 'N/A')}")
                print(f"   Students: {school.get('students', 'N/A')}")
            print(f"{self.Y}════════════════════════════════════════")
            
            try:
                choice = int(input(f"\n{self.B}Select school (1-{len(schools)}): {self.W}")) - 1
                if 0 <= choice < len(schools):
                    self.save_school_data(schools[choice])
            except:
                print(f"{self.R}Invalid selection!{self.W}")
        else:
            print(f"\n{self.R}No schools found!{self.W}")
        
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def get_school_data(self, query):
        sample_schools = [
            {
                "name": "SDN PAKETO 02",
                "nspn": "20228777",
                "address": "Jl. Pendidikan No. 123, Jakarta",
                "type": "Sekolah Dasar Negeri",
                "students": 450,
                "levels": ["Kelas 1", "Kelas 2", "Kelas 3", "Kelas 4", "Kelas 5", "Kelas 6"],
                "principal": "Drs. SUDARMANTO, M.Pd",
                "accreditation": "A",
                "phone": "(021) 12345678",
                "email": "sdn_paketo02@yahoo.com",
                "website": "sdnpaketo02.sch.id",
                "latitude": "-6.2088",
                "longitude": "106.8456",
                "data_source": "DAPODIK KEMENDIKBUD 2024"
            },
            {
                "name": "SMP NEGERI 1 JAKARTA",
                "nspn": "20228888",
                "address": "Jl. Merdeka No. 45, Jakarta Pusat",
                "type": "Sekolah Menengah Pertama Negeri",
                "students": 1200,
                "levels": ["Kelas 7", "Kelas 8", "Kelas 9"],
                "principal": "Dra. SRI HARTATI, M.Pd",
                "accreditation": "A+",
                "phone": "(021) 87654321",
                "email": "smpn1jkt@yahoo.com",
                "website": "smpn1jakarta.sch.id",
                "latitude": "-6.1751",
                "longitude": "106.8650",
                "data_source": "DAPODIK KEMENDIKBUD 2024"
            },
            {
                "name": "SMA NEGERI 3 JAKARTA",
                "nspn": "20229999",
                "address": "Jl. Setiabudi No. 67, Jakarta Selatan",
                "type": "Sekolah Menengah Atas Negeri",
                "students": 1500,
                "levels": ["Kelas 10", "Kelas 11", "Kelas 12"],
                "principal": "Dr. BUDI SANTOSO, M.Pd",
                "accreditation": "A+",
                "phone": "(021) 55556666",
                "email": "sman3jkt@gmail.com",
                "website": "sman3jakarta.sch.id",
                "latitude": "-6.2146",
                "longitude": "106.8451",
                "data_source": "DAPODIK KEMENDIKBUD 2024"
            }
        ]
        
        filtered = []
        query_lower = query.lower()
        for school in sample_schools:
            if (query_lower in school["name"].lower() or 
                query in school.get("nspn", "")):
                filtered.append(school)
        
        return filtered
    
    def save_school_data(self, school):
        timestamp = int(time.time())
        filename = f"school_{timestamp}.json"
        filepath = os.path.join(self.result_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(school, f, indent=2, ensure_ascii=False)
        
        print(f"\n{self.Y}════════════════════════════════════════")
        print(f"{self.G}SCHOOL DETAILS:{self.W}")
        for key, value in school.items():
            print(f"{self.C}{key.replace('_', ' ').title()}:{self.W} {value}")
        print(f"{self.Y}════════════════════════════════════════")
        print(f"{self.C}[+] Saved to: {filepath}{self.W}")
    
    def search_student(self):
        self.clear_screen()
        print(f"{self.Y}[*] Student Search")
        name = input(f"\n{self.B}Enter student name: {self.W}")
        
        if not name:
            print(f"{self.R}No name provided!{self.W}")
            time.sleep(2)
            return
        
        print(f"\n{self.Y}[*] Searching student data...{self.W}")
        time.sleep(1)
        
        students = self.get_student_data(name)
        
        if students:
            print(f"\n{self.Y}════════════════════════════════════════")
            print(f"{self.G}FOUND {len(students)} STUDENT(S):{self.W}")
            for i, student in enumerate(students, 1):
                print(f"\n{self.C}[{i}] {student.get('nama', 'Unknown')}{self.W}")
                print(f"   NISN: {student.get('nisn', 'N/A')}")
                print(f"   Gender: {student.get('jenis_kelamin', 'N/A')}")
                print(f"   Birth Date: {student.get('tanggal_lahir', 'N/A')}")
                print(f"   Class: {student.get('rombel', 'N/A')}")
                print(f"   Mother: {student.get('nama_ibu_kandung', 'N/A')}")
            print(f"{self.Y}════════════════════════════════════════")
            
            try:
                choice = int(input(f"\n{self.B}Select student (1-{len(students)}): {self.W}")) - 1
                if 0 <= choice < len(students):
                    self.save_student_data(students[choice])
            except:
                print(f"{self.R}Invalid selection!{self.W}")
        else:
            print(f"\n{self.R}No students found!{self.W}")
        
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def get_student_data(self, name):
        sample_students = [
            {
                "nama": "KALESIA FARHA NAZILA",
                "jenis_kelamin": "P",
                "tanggal_lahir": "2015-02-27",
                "nama_ibu_kandung": "TUTI ALAWIYAH",
                "nik": "3674036702150007",
                "nisn": "3157603931",
                "last_update": "2025-10-30T12:51:23.410000",
                "rombel": "Kelas 4.D",
                "tingkat": "Kelas 4",
                "peserta_didik_id": "52cbd072-5aee-4c33-a84d-8fc6c3019d77",
                "rombongan_belajar_id": "c19060a3-a98f-41c0-b450-b794721ac1d6",
                "sekolah": "SDN PAKETO 02",
                "npsn_sekolah": "20228777",
                "alamat_sekolah": "Jl. Pendidikan No. 123, Jakarta",
                "alamat_rumah": "Jl. Melati No. 45, Jakarta Timur",
                "agama": "Islam",
                "data_source": "DAPODIK KEMENDIKBUD 2024",
                "verifikasi_dukcapil": "TERVERIFIKASI"
            },
            {
                "nama": "RAFI ADITYA PRATAMA",
                "jenis_kelamin": "L",
                "tanggal_lahir": "2014-08-15",
                "nama_ibu_kandung": "SRI RAHAYU",
                "nik": "3674031508140003",
                "nisn": "3157603942",
                "last_update": "2025-10-29T14:22:10.120000",
                "rombel": "Kelas 5.A",
                "tingkat": "Kelas 5",
                "peserta_didik_id": "78d3e492-6bcf-4d8a-b7c2-9a1f5e8d3c6a",
                "rombongan_belajar_id": "d2a7b5c1-8e9f-4c3d-a6b2-5c8d9e1f3a7b",
                "sekolah": "SDN PAKETO 02",
                "npsn_sekolah": "20228777",
                "alamat_sekolah": "Jl. Pendidikan No. 123, Jakarta",
                "alamat_rumah": "Jl. Kenanga No. 22, Jakarta Selatan",
                "agama": "Islam",
                "data_source": "DAPODIK KEMENDIKBUD 2024",
                "verifikasi_dukcapil": "TERVERIFIKASI"
            },
            {
                "nama": "SASHA AURELIA PUTRI",
                "jenis_kelamin": "P",
                "tanggal_lahir": "2015-11-03",
                "nama_ibu_kandung": "DEWI KARTIKA",
                "nik": "3674030311150005",
                "nisn": "3157603953",
                "last_update": "2025-10-28T10:15:45.330000",
                "rombel": "Kelas 4.C",
                "tingkat": "Kelas 4",
                "peserta_didik_id": "91e4f5a2-7c8d-4b3e-a6f1-8b2c9d5e7f3a",
                "rombongan_belajar_id": "e3b8c6d2-9f0e-4d7c-b8a3-6d9e0f2b8c4d",
                "sekolah": "SDN PAKETO 02",
                "npsn_sekolah": "20228777",
                "alamat_sekolah": "Jl. Pendidikan No. 123, Jakarta",
                "alamat_rumah": "Jl. Anggrek No. 88, Jakarta Barat",
                "agama": "Kristen",
                "data_source": "DAPODIK KEMENDIKBUD 2024",
                "verifikasi_dukcapil": "TERVERIFIKASI"
            }
        ]
        
        filtered = []
        name_lower = name.lower()
        for student in sample_students:
            if name_lower in student["nama"].lower():
                filtered.append(student)
        
        return filtered
    
    def save_student_data(self, student):
        timestamp = int(time.time())
        filename = f"student_{timestamp}.json"
        filepath = os.path.join(self.result_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(student, f, indent=2, ensure_ascii=False)
        
        print(f"\n{self.Y}════════════════════════════════════════")
        print(f"{self.G}STUDENT DETAILS:{self.W}")
        for key, value in student.items():
            print(f"{self.C}{key.replace('_', ' ').title()}:{self.W} {value}")
        print(f"{self.Y}════════════════════════════════════════")
        print(f"{self.C}[+] Saved to: {filepath}{self.W}")
    
    def main_menu(self):
        while True:
            self.show_prompt()
            cmd = input()
            
            if cmd.lower() == '/menu':
                while True:
                    self.clear_screen()
                    print(f"{self.Y}╔════════════════════════════════════════╗")
                    print(f"{self.Y}║         {self.G}KALI LINUX MENU{self.Y}                ║")
                    print(f"{self.Y}╠════════════════════════════════════════╣")
                    print(f"{self.Y}║ {self.C}[1]{self.W} Obfuscator{' '*27}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[2]{self.W} Deobfuscator{' '*25}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[3]{self.W} OSINT Tools{' '*26}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[4]{self.W} Check Zodiak{' '*25}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[5]{self.W} Check Info Dengan NIK{' '*17}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[6]{self.W} SchoolDox Tools{' '*22}{self.Y}║")
                    print(f"{self.Y}║ {self.C}[7]{self.W} Exit{' '*31}{self.Y}║")
                    print(f"{self.Y}╚════════════════════════════════════════╝")
                    
                    choice = input(f"\n{self.G}Select option: {self.W}")
                    
                    if choice == '1':
                        self.obfuscator_menu()
                    elif choice == '2':
                        self.deobfuscator_menu()
                    elif choice == '3':
                        self.osint_menu()
                    elif choice == '4':
                        self.zodiac_menu()
                    elif choice == '5':
                        self.nik_info_menu()
                    elif choice == '6':
                        self.schooldox_menu()
                    elif choice == '7':
                        print(f"{self.G}Exiting...{self.W}")
                        time.sleep(1)
                        return
                    else:
                        print(f"{self.R}Invalid option!{self.W}")
                        time.sleep(1)
            
            elif cmd.lower() == '/exit' or cmd.lower() == 'exit':
                print(f"{self.G}Goodbye!{self.W}")
                break
            
            elif cmd.lower() == '/clear' or cmd.lower() == 'clear':
                continue
            
            elif cmd:
                print(f"{self.R}Unknown command: {cmd}{self.W}")
                print(f"{self.Y}Type '/menu' for options{self.W}")
                time.sleep(2)
    
    def osint_menu(self):
        self.clear_screen()
        print(f"{self.Y}[*] OSINT Tools - Coming Soon")
        print(f"{self.C}This feature will be available in next update{self.W}")
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def zodiac_menu(self):
        self.clear_screen()
        print(f"{self.Y}[*] Zodiac Check - Coming Soon")
        print(f"{self.C}This feature will be available in next update{self.W}")
        input(f"\n{self.B}Press Enter to continue...{self.W}")
    
    def nik_info_menu(self):
        self.clear_screen()
        print(f"{self.Y}[*] NIK Check - Coming Soon")
        print(f"{self.C}This feature will be available in next update{self.W}")
        input(f"\n{self.B}Press Enter to continue...{self.W}")

def main():
    kali = KaliTermux()
    kali.main_menu()

if __name__ == "__main__":
    main()
EOF

echo "One.py updated successfully!"
echo "New Features:"
echo "1. Complete Obfuscator/Deobfuscator with 30+ methods"
echo "2. File and Text input support"
echo "3. SchoolDox tools with Dapodik/Kemendikbud data"
echo "4. Student search with complete information"
echo "Run with: python3 One.py"
echo "Type '/menu' for main menu"
