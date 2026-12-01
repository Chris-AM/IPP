package com.example.weatherapp;

import android.os.Bundle;
import android.widget.ListView;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

import java.util.ArrayList;
import java.util.List;

public class ListActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        setContentView(R.layout.activity_list);
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main), (v, insets) -> {
            Insets systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars());
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom);
            return insets;
        });

        // Datos: 5 ciudades
        List<Ciudad> ciudades = new ArrayList<>();
        ciudades.add(new Ciudad("Santiago", "Chile"));
        ciudades.add(new Ciudad("Buenos Aires", "Argentina"));
        ciudades.add(new Ciudad("Lima", "Perú"));
        ciudades.add(new Ciudad("Madrid", "España"));
        ciudades.add(new Ciudad("Ciudad de México", "México"));

        // Conectar el adapter al ListView
        ListView listaCiudades = findViewById(R.id.listaCiudades);
        MyAdapter adapter = new MyAdapter(this, ciudades);
        listaCiudades.setAdapter(adapter);
    }

}