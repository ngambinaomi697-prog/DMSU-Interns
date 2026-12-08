public class Concatenation {
    public static void main(String[] args) {
        String firstname = "Naomi";
        String lastname= "Ng'ambi";
        String role = "Sci4o Pre-Bachelors Intern";
        String department= "Data Department";
        String organization = "MLW";

        System.out.println("My name is" + firstname + " " + lastname);
        System.out.println("I am a " + role + " in the " + department + " at " + organization);

        int age1 = 20;
        String age2 = "21";
        String age3= age1+age2;
        System.out.println("I am " + age1 + " years old");
        System.out.println("I am " + age3 + " years old");
        System.out.println("I will be " + age3 + " years old  in the next 20 years"); 
    
        String txt = "I would like to learn more about \"Java\" programming language";
        System.out.println(txt);
 
        String txt2 = "It'\'s a great day to learn \"Java\" programming language";
        System.out.println(txt2); 




    }


}