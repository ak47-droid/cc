import java.net.HttpURLConnection;
import java.net.URL;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.Scanner;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

public class RsToDollar {
    public static void main(String[] args) throws Exception {
        String url = "http://127.0.0.1:8796/convert"; // Flask server must run on port 8796
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter the amount in INR: ");
        double amount = sc.nextDouble();
        sc.close();

        // JSON payload
        String jsonContentString = "{\"rs\":" + amount + "}";

        // Open connection
        URL urlObj = new URL(url);
        HttpURLConnection conn = (HttpURLConnection) urlObj.openConnection();
        conn.setRequestMethod("POST");
        conn.setRequestProperty("Content-Type", "application/json");
        conn.setDoOutput(true);

        // Send request body
        try (OutputStream os = conn.getOutputStream()) {
            os.write(jsonContentString.getBytes(StandardCharsets.UTF_8));
        }

        // Read response
        int resCode = conn.getResponseCode();
        BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream()));
        StringBuilder response = new StringBuilder();
        String responseLine;
        while ((responseLine = br.readLine()) != null) {
            response.append(responseLine);
        }
        br.close();

        // Print results
        System.out.println("Response code: " + resCode);
        System.out.println("Response: " + response.toString());
    }
}
