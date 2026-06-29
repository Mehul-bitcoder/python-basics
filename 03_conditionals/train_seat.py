seat_type = input("Enter seat type (sleeper/AC/general luxury)")


match seat_type:
    case "sleeper":
        print("sleeper - no ac beds avaialble ")
    case "ac":
        print("Ac is air conditioned ")
    case "general":
        print("general - cheapest option ")
    case "luxury":
        print("luxury - premium seats  ")
    case _:
        print("invalide seat type")
