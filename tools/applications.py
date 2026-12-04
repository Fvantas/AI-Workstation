import subprocess



def create_response(success, message):
    return {
        "success": success,
        "message": message
    }



def open_app(app_name):
    try:
        result = subprocess.run(["open", "-a", app_name])
        if result.returncode == 0:
            return create_response(True, "Launched successfully.")
        else:
            return create_response(False, "Failed to launch.")
    except Exception as e:
            return create_response(False, f"An unexpected error occurred: {str(e)}")


