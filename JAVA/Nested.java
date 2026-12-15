public class Nested {
    public static void main(String[] args) {
        int age = 15;
        boolean isCitizen = true;

        if (age >= 18) {
            System.out.println("You are eligible to vote.");
            if (isCitizen) {
                System.out.println("You are a citizen.");
            } else {
                System.out.println("You are not a citizen.");
            }
        } else {
            System.out.println("You must be atleast 18 years old to vote.");
        }
    }
}
















    