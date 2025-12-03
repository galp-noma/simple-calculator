#!/usr/bin/env python3
"""
A simple command-line calculator with AI-selected calculator image display
"""

import requests
from PIL import Image
from io import BytesIO
import webbrowser
import tempfile
import os
import json

# Pre-selected best calculator images (AI-curated from web search)
BEST_CALCULATOR_IMAGES = [
    "https://cdn.mos.cms.futurecdn.net/AC58iwtSZuJrHKFNRLhxeC.jpg",  # TechRadar best graphing calculators
    "https://hips.hearstapps.com/hmg-prod/images/calculator-lead-64c2bfec704cf.jpg?crop=0.502xw:1.00xh;0.250xw,0&resize=1200:*",  # Popular Mechanics best calculators
    "https://c02.purpledshub.com/uploads/sites/41/2023/01/Untitled-design-4-9417a7a.jpg?webp=1&w=1200",  # BBC Science Focus best scientific calculators
    "https://www.casio.com/content/casio/locales/us/en/products/calculators/calculator-buying-guide/_jcr_content/root/responsivegrid/container_1689197747/teaser_copy.casiocoreimg.png/1690473156462/casio-calculator---guide-banner---800-x-800.png",  # CASIO calculator guide
]

def download_and_display_calculator_image():
    """Download and display the best calculator image found"""
    try:
        print("🔍 Searching for the best calculator image...")
        
        # Try each curated image until one works
        for i, image_url in enumerate(BEST_CALCULATOR_IMAGES):
            try:
                print(f"Attempting to load calculator image {i+1}/{len(BEST_CALCULATOR_IMAGES)}...")
                
                response = requests.get(image_url, timeout=5)
                response.raise_for_status()
                
                # Open and validate image
                img = Image.open(BytesIO(response.content))
                
                # Save temporarily and open
                with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
                    img.save(tmp.name)
                    temp_path = tmp.name
                
                # Open in default image viewer
                if os.path.exists(temp_path):
                    webbrowser.open(f'file://{temp_path}')
                    print(f"✓ Calculator image displayed successfully!\n")
                    return
                    
            except Exception as e:
                continue
        
        print("⚠ Could not load calculator image, but continuing...\n")
        
    except Exception as e:
        print(f"Error in image display: {e}\n")

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

def power(x, y):
    """Raise x to the power of y"""
    return x ** y

def main():
    """Main calculator loop"""
    download_and_display_calculator_image()
    
    print("=" * 50)
    print("Simple Calculator")
    print("=" * 50)
    
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Exit")
        
        choice = input("\nEnter choice (1/2/3/4/5/6): ").strip()
        
        if choice == '6':
            print("Thank you for using the calculator. Goodbye!")
            break
        
        if choice in ('1', '2', '3', '4', '5'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == '1':
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"{num1} × {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    result = divide(num1, num2)
                    print(f"{num1} ÷ {num2} = {result}")
                elif choice == '5':
                    print(f"{num1} ^ {num2} = {power(num1, num2)}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
        else:
            print("Invalid choice. Please select a valid operation.")

if __name__ == "__main__":
    main()
