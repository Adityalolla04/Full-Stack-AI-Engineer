"""Model an enrollment saga and compensate for a declined payment."""


def enroll(payment_approved):
    effects = ["seat reserved"]
    if payment_approved:
        effects.extend(("payment captured", "access granted"))
        return effects
    effects.append("payment declined")
    effects.append("seat reservation released")
    return effects


def main():
    print("Approved flow:", enroll(payment_approved=True))
    print("Declined flow:", enroll(payment_approved=False))


if __name__ == "__main__":
    main()
