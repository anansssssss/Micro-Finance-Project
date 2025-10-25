import random
import pandas as pd

class Borrower:
    def __init__(self, name, reliability, loan_amount):
        self.name = name
        self.reliability = reliability
        self.loan_amount = loan_amount
        self.remaining_balance = loan_amount
        self.defaulted = False
        self.missed_payments = 0
        self.consecutive_misses = 0
        self.total_paid = 0
        self.amount_paid_this_month = 0

    def apply_interest(self, rate):
        """Apply small monthly interest to the remaining balance."""
        if not self.defaulted:
            self.remaining_balance *= (1 + rate)

    def make_payment(self, monthly_payment):
        """Try to pay this month's loan installment."""
        self.amount_paid_this_month = 0  # reset
        if self.defaulted:
            return False

        # Random chance to fail payment
        if random.random() > self.reliability:
            self.missed_payments += 1
            self.consecutive_misses += 1
            return False

        # Successful payment
        payment = min(monthly_payment, self.remaining_balance)
        self.remaining_balance -= payment
        self.amount_paid_this_month = payment
        self.total_paid += payment
        self.consecutive_misses = 0
        return True

    def update_reliability(self, paid):
        """Adjust reliability and check for default."""
        if paid:
            self.reliability = min(1.0, self.reliability + 0.01)
        else:
            self.reliability = max(0.0, self.reliability - 0.03)

        # Default after 2 consecutive missed payments
        if self.consecutive_misses >= 2:
            self.defaulted = True


class Simulation:
    def __init__(self, borrowers, months, interest_rate=0.01):
        self.borrowers = borrowers
        self.months = months
        self.results = []
        self.interest_rate = interest_rate  # 1% monthly by default

    def run(self):
        print("✅ Simulation starting...\n")
        total_defaults = 0
        cumulative_paid = 0

        # --- Month 0 (initial state) ---
        print("📅 --- Month 0 ---\n")
        print("💬 Initial Borrower Status:")
        for b in self.borrowers:
            print(f" - {b.name}: Reliability={b.reliability:.2f} | "
                  f"Initial Loan=${b.loan_amount:.2f} | Remaining=${b.remaining_balance:.2f}")

        self.results.append({
            "Month": 0,
            "Defaults This Month": 0,
            "Total Defaults": 0,
            "Default Rate": 0.0,
            "Average Reliability": sum(b.reliability for b in self.borrowers) / len(self.borrowers),
            "Total Missed Payments": 0,
            "Amount Paid This Month": 0.0,
            "Cumulative Paid": 0.0
        })

        # --- Monthly Simulation Loop ---
        for month in range(1, self.months + 1):
            print(f"\n📅 --- Month {month} ---")

            # Apply monthly interest before payment cycle
            for b in self.borrowers:
                b.apply_interest(self.interest_rate)

            month_defaults = 0
            month_paid = 0
            total_missed = 0
            reliabilities = []

            # Step 1: simulate payments
            for b in self.borrowers:
                paid = b.make_payment(monthly_payment=50)

                if not paid and not b.defaulted:
                    # Missed → add late fee
                    b.remaining_balance += 50 * 1.05

                b.update_reliability(paid)
                month_paid += b.amount_paid_this_month
                total_missed += b.missed_payments
                reliabilities.append(b.reliability)

                # Track new defaults
                if b.defaulted and b.consecutive_misses == 2:
                    month_defaults += 1

            # Step 2: redistribute debt if any new defaults
            defaulters = [b for b in self.borrowers if b.defaulted and b.remaining_balance > 0]
            if defaulters:
                active = [b for b in self.borrowers if not b.defaulted]
                if active:
                    for d in defaulters:
                        shared_amount = d.remaining_balance / len(active)
                        for a in active:
                            a.remaining_balance += shared_amount
                        print(f"⚠️ Borrower {d.name} defaulted. "
                              f"Remaining ${d.remaining_balance:.2f} divided among {len(active)} active members.")
                        d.remaining_balance = 0

            total_defaults = len([b for b in self.borrowers if b.defaulted])
            default_rate = total_defaults / len(self.borrowers)
            avg_reliability = sum(reliabilities) / len(reliabilities)
            cumulative_paid += month_paid

            # Print borrower details
            print("\n💬 Borrower Status:")
            for b in self.borrowers:
                print(f" - {b.name}: {'❌ DEFAULTED' if b.defaulted else '✅ Active'} | "
                      f"Reliability={b.reliability:.2f} | "
                      f"Remaining=${b.remaining_balance:.2f} | "
                      f"Missed={b.missed_payments} | "
                      f"Paid This Month=${b.amount_paid_this_month:.2f} | Total Paid=${b.total_paid:.2f}")

            # Monthly summary
            print(f"\n📊 Month {month} Summary: "
                  f"{month_defaults} new defaults | "
                  f"{default_rate:.2%} total defaults | "
                  f"Avg reliability: {avg_reliability:.2f} | "
                  f"Total missed payments: {total_missed} | "
                  f"Amount paid this month: ${month_paid:.2f} | "
                  f"Cumulative paid: ${cumulative_paid:.2f}")

            self.results.append({
                "Month": month,
                "Defaults This Month": month_defaults,
                "Total Defaults": total_defaults,
                "Default Rate": default_rate,
                "Average Reliability": avg_reliability,
                "Total Missed Payments": total_missed,
                "Amount Paid This Month": month_paid,
                "Cumulative Paid": cumulative_paid
            })

        print("\n✅ Simulation complete.\n")
        return pd.DataFrame(self.results)

    @staticmethod
    def create_random_group(size):
        """Generate one group of random borrowers."""
        return [
            Borrower(
                name=f"Borrower_{i}",
                reliability=random.uniform(0.7, 0.95),
                loan_amount=random.randint(200, 600)
            )
            for i in range(1, size + 1)
        ]
