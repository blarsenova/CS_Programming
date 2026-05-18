import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;

public class SimpleServer {

    private static final int PORT = 8080;

    public static void main(String[] args) {
        System.out.println("Server is starting and listening on port " + PORT + "...");

        // ServerSocket listens for incoming network requests
        try (ServerSocket serverSocket = new ServerSocket(PORT)) {

            // This blocks the program until a client connects
            try (Socket clientSocket = serverSocket.accept()) {
                System.out.println("Client connected successfully!");

                // Setup streams to read from and write to the client
                BufferedReader in = new BufferedReader(new InputStreamReader(clientSocket.getInputStream()));
                PrintWriter out = new PrintWriter(clientSocket.getOutputStream(), true);

                // Read the client's message
                String clientMessage = in.readLine();
                System.out.println("Received from client: " + clientMessage);

                // Process and respond back
                String response = "Hello Client! I processed your message: '" + clientMessage + "'";
                out.println(response);
                System.out.println("Sent response to client.");
            }

        } catch (Exception e) {
            System.err.println("Server exception: " + e.getMessage());
            e.printStackTrace();
        }
    }
}

