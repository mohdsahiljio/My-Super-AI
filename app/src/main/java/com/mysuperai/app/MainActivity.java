package com.mysuperai.app;

import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.view.Gravity;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;

public class MainActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setGravity(Gravity.CENTER);
        layout.setPadding(30, 30, 30, 30);
        layout.setBackgroundColor(Color.rgb(15, 20, 35));

        TextView title = new TextView(this);
        title.setText("MY SUPER AI");
        title.setTextSize(30);
        title.setTextColor(Color.WHITE);
        title.setGravity(Gravity.CENTER);

        TextView subtitle = new TextView(this);
        subtitle.setText("Your Personal AI Assistant");
        subtitle.setTextSize(16);
        subtitle.setTextColor(Color.LTGRAY);
        subtitle.setGravity(Gravity.CENTER);

        EditText input = new EditText(this);
        input.setHint("Ask me anything...");
        input.setTextColor(Color.WHITE);
        input.setHintTextColor(Color.GRAY);
        input.setSingleLine(false);

        Button send = new Button(this);
        send.setText("GET STARTED");

        TextView result = new TextView(this);
        result.setText("Welcome to My Super AI!");
        result.setTextSize(16);
        result.setTextColor(Color.WHITE);
        result.setGravity(Gravity.CENTER);

        send.setOnClickListener(v -> {
            String question = input.getText().toString().trim();

            if (question.isEmpty()) {
                result.setText("Please enter your question.");
            } else {
                result.setText("Your message: " + question
                    + "\n\nAI connection will be added next.");
            }
        });

        layout.addView(title);
        layout.addView(subtitle);
        layout.addView(input);
        layout.addView(send);
        layout.addView(result);

        setContentView(layout);
    }
}
