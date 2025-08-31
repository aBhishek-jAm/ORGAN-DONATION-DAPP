# Organ Donation Web App

A simple blockchain-based web application for matching organ donors and recipients. This project securely records donor, recipient, and matching transactions using a custom blockchain, and provides an intuitive interface for registration and matching.

## Table of Contents
- [Features](#features)
- [Screenshots](#screenshots)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [File Structure](#file-structure)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Home Page:** View registered donors and recipients, sorted by urgency.
- **Donor Registration:** Submit donor details (name, age, sex, blood type, organ, address).
- **Recipient Registration:** Submit recipient details (name, age, sex, blood type, organ, address, urgency).
- **Matching System:** Automatically matches donors and recipients by organ and blood type.
- **Blockchain Backend:** All transactions (registrations, matches) are recorded on a custom blockchain for transparency and security.

## Screenshots

### 1. Home Page
Shows total donors registered, tables of donors and recipients, sorted by urgency.
```
Organ Donation Web App

Home | Donor Registration | Recipient Registration | Matches

Home
Total Donors Registered: 0

Donors
| Name | Age | Sex | Blood Type | Organ | Address |

Recipients
| Name | Age | Sex | Blood Type | Organ | Urgency | Address |
```
![Home Page]<img width="979" height="463" alt="image" src="https://github.com/user-attachments/assets/0514b239-f373-4c77-be27-1533ca6bee1a" />


---

### 2. Donor Registration
Form to register as a donor.
```
Donor Registration

Name: (Enter your full name)
Age: (Enter your age in years)
Sex: (Specify your gender, e.g., Male, Female, Other)
Blood Type: (Enter your blood group, e.g., A+, B-, AB+)
Organ: (Specify the organ you are donating, e.g., Kidney, Liver)
Address: (Enter your full address, including city and state)
[Submit]
```
![Donor Registration]<img width="979" height="453" alt="image" src="https://github.com/user-attachments/assets/b051a6e7-36ba-428d-b85a-ddccbb20ad0f" />


---

### 3. Recipient Registration
Form to register as a recipient.
```
Recipient Registration

Name: (Enter your full name)
Age: (Enter your age in years)
Sex: (Specify your gender, e.g., Male, Female, Other)
Blood Type: (Enter your blood group, e.g., A+, B-, AB+)
Organ: (Specify the organ you need, e.g., Kidney, Liver)
Address: (Enter your full address, including city and state)
Urgency (1-10): (Rate your urgency level, with 1 being least urgent and 10 most urgent)
[Submit]
```
![Recipient Registration]<img width="979" height="449" alt="image" src="https://github.com/user-attachments/assets/9a35a335-1c28-4a77-a9e6-576060254b9c" />


---

### 4. Matches
Shows matched donors and recipients.
```
Matches

| Donor Name | Recipient Name | Organ | Blood Type |
| Prajwal | Manoj | Liver | A+ |
```
![Matches Page]<img width="979" height="464" alt="image" src="https://github.com/user-attachments/assets/70e6ad22-a4f1-4d8a-990d-084aa70d1018" />


---

## How It Works

1. **Donors and recipients register using respective forms.**
2. **Registrations are stored and also added as blockchain transactions.**
3. **Recipient list is sorted by urgency for prioritization.**
4. **Matching checks for compatible organ and blood type; successful matches are recorded and shown.**
5. **All actions are logged onto a blockchain for traceability.**

### Blockchain

- Each block contains:
  - Index
  - Timestamp
  - List of transactions (donor/recipient registrations, matches)
  - Previous block's hash
- Transactions are reset after each block is created.

## Tech Stack

- **Backend:** Python, Flask
- **Blockchain:** Custom Python implementation (hashlib)
- **Frontend:** HTML, CSS (see screenshots for forms and tables)
- **Templating:** Flask `render_template`

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/aBhishek-jAm/organ-donation-blockchain.git
   cd organ-donation-blockchain
   ```
2. **Install Python dependencies**
   ```bash
   pip install flask
   ```
3. **Run the app**
   ```bash
   python app.py
   ```
4. **Access via browser:** Navigate to `http://localhost:5000`

## Usage

- Register as a donor or recipient using navigation bar.
- View all donors and recipients on home page.
- Click "Matches" to see current matches based on organ and blood type.

## File Structure

```
organ-donation-blockchain/
├── app.py                # Flask backend
├── blockchain.py         # Blockchain logic
├── templates/
│   ├── index.html
│   ├── donor_form.html
│   ├── recipient_form.html
│   └── match.html
├── static/
│   └── style.css         # CSS styling
├── README.md             # This file
```

## Contributing

Contributions are welcome! Please open issues or pull requests for improvements, bug fixes, or new features.

## License

This project is open source and available under the MIT License.

---

**Developed by [aBhishek-jAm](https://github.com/aBhishek-jAm)**
