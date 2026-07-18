import java.util.Scanner;
import java.util.InputMismatchException;

public class SimpleInterestCalculator {
    
    // Method to calculate simple interest
    public static double calculateSimpleInterest(double principal, double rate, double time) {
        return (principal * rate * time) / 100;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        try {
            System.out.print("Enter the principal amount: ");
            double p = scanner.nextDouble();
            
            System.out.print("Enter the annual interest rate (%): ");
            double r = scanner.nextDouble();
            
            System.out.print("Enter the time (in years): ");
            double t = scanner.nextDouble();
            
            double interest = calculateSimpleInterest(p, r, t);
            double totalAmount = p + interest;
            
            // Display the results formatted to 2 decimal places
            System.out.printf("%nSimple Interest: %.2f%n", interest);
            System.out.printf("Total Amount: %.2f%n", totalAmount);
            
        } catch (InputMismatchException e) {
            System.out.println("Invalid input. Please enter numerical values only.");
        } finally {
            // Close the scanner to prevent resource leaks
            scanner.close();
        }
    }
}
