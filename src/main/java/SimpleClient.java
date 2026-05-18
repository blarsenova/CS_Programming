import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

public class SimpleClient {
    private static final String HOST = "localhost";
    private static final int PORT = 8080;

    public static void main(String[] args) {
        System.out.println("Connecting to server at " + HOST + ":" + PORT + "...");

        // Socket establishes the network connection to the server
        try (Socket socket = new Socket(HOST, PORT)) {

            // Setup streams to write to and read from the server
            PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
            BufferedReader in = new BufferedReader(new InputStreamReader(socket.getInputStream()));

            // Send a message to the server
            String messageToSend = "Ping from Java Client!";
            out.println(messageToSend);
            System.out.println("Sent: " + messageToSend);

            // Read the server's response
            String serverResponse = in.readLine();
            System.out.println("Received from server: " + serverResponse);

        } catch (Exception e) {
            System.err.println("Client exception: " + e.getMessage());
            e.printStackTrace();
        }
    }
}

