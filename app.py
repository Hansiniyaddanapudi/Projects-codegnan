class Donor:
    def __init__(self, donor_id, name, age, blood_group, phone):
        self.donor_id = donor_id
        self.name = name
        self.age = age
        self.blood_group = blood_group
        self.phone = phone

    def display(self):
        print(f"{self.donor_id:<10}{self.name:<20}{self.age:<10}{self.blood_group:<15}{self.phone}")


class BloodBank:
    def __init__(self):
        self.donors = []

    def add_donor(self):
        donor_id = input("Enter Donor ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        blood_group = input("Enter Blood Group: ").upper()
        phone = input("Enter Phone Number: ")

        donor = Donor(donor_id, name, age, blood_group, phone)
        self.donors.append(donor)
        print("\nDonor added successfully!\n")

    def view_donors(self):
        if not self.donors:
            print("\nNo donor records found.\n")
            return

        print("\n------------------ DONOR LIST ------------------")
        print(f"{'ID':<10}{'Name':<20}{'Age':<10}{'Blood Group':<15}{'Phone'}")
        print("-" * 60)

        for donor in self.donors:
            donor.display()

        print()

    def search_donor(self):
        bg = input("Enter Blood Group to Search: ").upper()
        found = False

        print(f"\nDonors with Blood Group {bg}:")
        print(f"{'ID':<10}{'Name':<20}{'Age':<10}{'Blood Group':<15}{'Phone'}")
        print("-" * 60)

        for donor in self.donors:
            if donor.blood_group == bg:
                donor.display()
                found = True

        if not found:
            print("No donor found.\n")

    def delete_donor(self):
        donor_id = input("Enter Donor ID to Delete: ")

        for donor in self.donors:
            if donor.donor_id == donor_id:
                self.donors.remove(donor)
                print("Donor deleted successfully!\n")
                return

        print("Donor ID not found.\n")


def main():
    bank = BloodBank()

    while True:
        print("========== BLOOD BANK MANAGEMENT SYSTEM ==========")
        print("1. Add Donor")
        print("2. View All Donors")
        print("3. Search Donor by Blood Group")
        print("4. Delete Donor")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bank.add_donor()

        elif choice == "2":
            bank.view_donors()

        elif choice == "3":
            bank.search_donor()

        elif choice == "4":
            bank.delete_donor()

        elif choice == "5":
            print("Thank you for using Blood Bank Management System!")
            break

        else:
            print("Invalid Choice! Please try again.\n")


if __name__ == "__main__":
    main()