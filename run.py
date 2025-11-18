from app import create_app

app = create_app()

@app.errorhandler(404)
def not_found(e):
    print(e)
    return {"error": "Not found"}, 404

if __name__=="__main__":
    app.run()
