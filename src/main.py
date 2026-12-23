import sys
from enum import Enum
from textnode import *

def main():
    anchor = TextNode("this is some anchor text", "link", "https://www.boot.dev")
    print(anchor)

if __name__ == "__main__":
    main()