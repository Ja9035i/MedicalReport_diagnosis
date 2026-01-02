from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

def main():
    print("Hello from medical-diagonise!")


if __name__ == "__main__":
    main()
