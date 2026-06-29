def brew_chai(flavour):
    if flavour not in ["masala", "ginger", "cardamom"]:
        raise ValueError("Unsupported chai flavour")
    return f"{flavour} chai is brewed!"


brew_chai("mint")
