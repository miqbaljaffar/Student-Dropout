import pandas as pd
import os
from sqlalchemy import create_engine
 

# Define the input and output file paths
# Assuming your notebook is in the same directory as the 'data' folder
input_file_path = os.path.join('data', 'data.csv')
output_file_path = os.path.join('data', 'data_cleaned.csv') # You can change the output file name if needed

# Check if the input file exists
if not os.path.exists(input_file_path):
    print(f"Error: File '{input_file_path}' tidak ditemukan.")
    print("Pastikan file 'data.csv' ada di dalam folder 'data' pada direktori yang sama dengan notebook Anda.")
    print("Jika folder 'data' belum ada, silakan buat terlebih dahulu dan letakkan 'data.csv' di dalamnya.")
else:
    try:
        # Read the CSV file with semicolon as delimiter
        # Kita menggunakan 'try-except' untuk menangani potensi error saat membaca file
        print(f"Membaca file: {input_file_path}")
        df = pd.read_csv(input_file_path, delimiter=';')

        # Display the first few rows of the dataframe to verify
        print("\nData setelah dibaca (5 baris pertama):")
        print(df.head())

        # Display the shape of the dataframe (number of rows, number of columns)
        print(f"\nDimensi data: {df.shape[0]} baris, {df.shape[1]} kolom")

        # Save the cleaned dataframe to a new CSV file
        # index=False ensures that the dataframe index is not written to the CSV file
        df.to_csv(output_file_path, index=False, sep=',') # Using comma as separator for the new file
        print(f"\nData berhasil dirapikan dan disimpan sebagai '{output_file_path}'")
        print(f"File baru menggunakan koma (,) sebagai pemisah.")

    except pd.errors.EmptyDataError:
        print(f"Error: File '{input_file_path}' kosong.")
    except pd.errors.ParserError:
        print(f"Error: Tidak dapat mem-parsing file '{input_file_path}'. Pastikan formatnya benar dan pemisahnya adalah ';'.")
    except Exception as e:
        print(f"Terjadi error yang tidak terduga: {e}")


URL = "postgresql://postgres.yhkgbtirqfszhldsvktk:attritionjaya1108@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"
 
engine = create_engine(URL)
df.to_sql('students_dropout', engine)