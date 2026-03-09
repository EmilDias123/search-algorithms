import src

def main():
    try:
        print("Starting the program...\n Creator Yury Sergeevich Cheredinov")
        src.main() 
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        print("Execution completed.")

if __name__ == "__main__":
    main()