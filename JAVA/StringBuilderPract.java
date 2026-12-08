public class StringBuilderPract {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        sb.append(" Hello,");
        sb.append(" I love");
        sb.append("Java programming!");
        sb.append(" It\'s' a wonderful day.");
        sb.append(" to learn Java programming language.");
        sb.insert(30, " and python programming");

    
        System.out.println(sb);
    }
}