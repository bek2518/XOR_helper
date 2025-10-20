#!/usr/bin/python3
'''
A powerful and user-friendly command-line tool for XOR-based cipher analysis.
Helpful for CTF challenges and cryptographic exercises.

Features:
- XOR encryption/decryption with repeating keys
- Derive partial XOR key fragments using known plaintext
- Automatic input format detection (hex, base64, or ASCII)
Limitations:
- Designed for repeating-key XOR ciphers only
- Derive mode requires the initial segment of known plaintext and not for a segment in the middle of the text
Inspired by:
- Code-N-Crax / adwaCTF XOR challenges
Author: 
- 7h3d0c
'''

import argparse
import base64
import sys
from textwrap import dedent
from pathlib import Path

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    class DummyColor:
        def __getattr__(self, name): return ''
    Fore = Style = DummyColor()

def repeating_xor(data: bytes, key: bytes) -> bytes:
    '''
    Perform repeating-key XOR.
    '''
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

def decode_input(data: str) -> bytes:
    '''
    Automatically detect and decode hex, base64, or ASCII input.
    '''
    data = data.strip()
    for decoder in (lambda d: bytes.fromhex(d), base64.b64decode):
        try:
            decoded = decoder(data)
            if decoded:
                return decoded
        except Exception:
            continue
    return data.encode()

def derive_key(cipher: bytes, known_plain: bytes) -> bytes:
    '''
    Derive XOR key fragment from known plaintext.
    '''
    return bytes([c ^ p for c, p in zip(cipher, known_plain)])

def write_output(filename: str, content: str):
    '''
    Save content to file.
    '''
    try:
        Path(filename).write_text(content)
        print(f"{Fore.CYAN}[+] Output saved to: {filename}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}[!] Failed to save output: {e}{Style.RESET_ALL}")

def print_banner():
    banner = f"""{Fore.CYAN}
╔════════════════════════════════════════╗
║        XOR Helper - Cipher Tool        ║
║               by 7h3d0c                ║
╚════════════════════════════════════════╝
{Style.RESET_ALL}"""
    print(banner)

def main():
    parser = argparse.ArgumentParser(
        description="Perform XOR encryption, decryption, and key derivation.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=dedent("""\
            Examples:
              Derive key fragment:
                python xor_helper.py --cipher <hex> --known-plain "adwaCTF{" --mode derive

              Decrypt ciphertext:
                python xor_helper.py --cipher <hex|b64> --key Insight --mode decrypt

              Encrypt plaintext:
                python xor_helper.py --cipher "attack at dawn" --key secret --mode encrypt

              Save results to file:
                python xor_helper.py --cipher <hex> --key secret --mode decrypt --out result.txt
        """)
    )

    parser.add_argument("--cipher", required=True, help="Ciphertext or plaintext input (hex/base64/ascii)")
    parser.add_argument("--key", help="Key for encryption/decryption (string)")
    parser.add_argument("--known-plain", help="Known plaintext for key derivation")
    parser.add_argument("--mode", choices=["encrypt", "decrypt", "derive"], required=True, help="Operation mode")
    parser.add_argument("--out", help="Save output to file")
    parser.add_argument("--no-banner", action="store_true", help="Suppress banner output")

    args = parser.parse_args()

    if not args.no_banner:
        print_banner()

    if not args.cipher:
        if sys.stdin.isatty():
            print(f"{Fore.RED}[!] Please provide --cipher or pipe data via stdin.{Style.RESET_ALL}")
            sys.exit(1)
        data = sys.stdin.read().strip()
    else:
        data = args.cipher

    try:
        cipher = decode_input(args.cipher)
    except Exception as e:
        print(f"{Fore.RED}[!] Failed to decode input: {e}{Style.RESET_ALL}")
        sys.exit(1)

    output_text = ""

    # --- Derive Key ---
    if args.mode == "derive":
        if not args.known_plain:
            print(f"{Fore.RED}[!] --known-plain is required for derive mode.{Style.RESET_ALL}")
            sys.exit(1)
        known_plain = args.known_plain.encode()
        key_fragment = derive_key(cipher, known_plain)
        ascii_frag = key_fragment.decode(errors='replace')
        hex_frag = key_fragment.hex()
        output_text = f"Derived key fragment (ASCII): {ascii_frag}\nDerived key fragment (hex): {hex_frag}\n"
        print(f"{Fore.GREEN}[+] Derived key fragment (ASCII): {ascii_frag}")
        print(f"[+] Derived key fragment (hex):   {hex_frag}{Style.RESET_ALL}")

    # --- Encrypt / Decrypt ---
    elif args.mode in ("encrypt", "decrypt"):
        if not args.key:
            print(f"{Fore.RED}[!] --key is required for encryption/decryption.{Style.RESET_ALL}")
            sys.exit(1)
        key = args.key.encode()
        result = repeating_xor(cipher, key)
        if args.mode == "decrypt":
            output_text = result.decode(errors='replace')
            print(f"{Fore.GREEN}[+] Decrypted text:{Style.RESET_ALL} {output_text}")
        else:
            output_text = result.hex()
            print(f"{Fore.GREEN}[+] Encrypted hex:{Style.RESET_ALL} {output_text}")

    # --- Output to file ---
    if args.out:
        write_output(args.out, output_text)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Interrupted by user.{Style.RESET_ALL}")
        sys.exit(0)
