import java.util.Scanner;

public class Calculator { 
 public static void main (String[]args) {
    Scanner scanner= new Scanner(System.in);

    System.out.println("Enter first number:");
   double num1=scanner.nextDouble();

   System.out.println("Enter the operator sign (+,-,*,/):");
   char operator=scanner.next().charAt(0);

   System.out.println("Enter second number:");
   double num2=scanner.nextDouble();

  switch (operator) {
     case '+':
        System.out.println("Result:" +(num1+num2));
        break;
     case '-':
        System.out.println("Result:" +(num1-num2));
        break;
    case '*':
        System.out.println("Result:" +(num1*num2));
        break;
     case '/':
        if (num2 != 0) {
        System.out.println("Result:" +(num1/num2));}
        else{ 
            System.out.println("Error: value cannot divide by zero.");
        }
        break;
        default:
         System.out.println("Invalid operator.");
        }
        scanner.close();

}



}







