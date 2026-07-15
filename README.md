Skin Care Sales Management System (Python)
A robust, modular-based Skin Care Sales Management System built using Python and structural object-oriented principles. The system allows skincare wholesale administrators to effortlessly process sales transactions, manage bulk restocking, calculate dynamic invoicing, and persist accurate product records.

🚀 Features
Dynamic Transaction Invoicing: Generates comprehensive, column-aligned text file invoices for both sales purchases and supplier restocks, complete with unique timestamps, itemized breakdowns, custom discounts, and VAT additions.

Intuitive CLI Interface: A clean, user-friendly command-line terminal interface built to easily display product ecosystems, validate user inputs, and process transactions dynamically.

Persistent File Storage:

Save to File: Updates live inventory records back into a structured text database (products.txt) instantly after any sales or restock action.

Read from File: Directly streams the contents of the text file database into memory arrays/dictionaries for quick system-wide execution and display.

📂 File Architecture & Operations
The application leverages Python's native built-in file handling capabilities (open(), read(), write()) to manage data persistence seamlessly within the project directory.

main.py – The main execution entry point containing the user menu interaction loop.

operations.py – Houses the primary logic for processing mathematical transactions, billing calculations, and item counts.

read.py – Handles data retrieval, parsing the raw flat-file database into functional memory structures.

write.py – Manages data output, generating customer invoices and updating the inventory status.

products.txt – The centralized flat-file database where details such as Product Name, Brand, Price, and current Stock Quantity are formatted and stored.

🛠️ Tech Stack
Language: Python (Python 3.x)

Paradigm: Modular Programming & Functional Separation

Data Persistence: File I/O (Built-in Streams)

💻 How to Run
Clone this repository to your local machine:

Bash
git clone https://github.com/Abinesh-karki/Skin-Care-Sales-Management-System.git
Navigate into the application directory:

Bash
cd Skin-Care-Sales-Management-System/Developmenet
Run the application:

Bash
python main.py