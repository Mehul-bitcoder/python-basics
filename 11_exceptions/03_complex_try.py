def serve_chai(flavour):
    print(f"Preparing {flavour} chai...")
    try:
        if flavour == "unknown":
            raise ValueError("we do not serve this flavour")
    except ValueError as e:
        print(f"Error: {e}")
    else:
        print(f"{flavour} chai is ready to be served!")
    finally:
        print("Thank you for visiting our chai shop.")


serve_chai()
