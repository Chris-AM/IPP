package com.example.weatherapp;

import android.content.Context;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import android.widget.TextView;

import java.util.List;

public class MyAdapter extends BaseAdapter {
    private final Context context;
    private final List<Ciudad> ciudades;

    public MyAdapter(Context context, List<Ciudad> ciudades) {
        this.context = context;
        this.ciudades = ciudades;
    }

    @Override
    public int getCount() {
        return ciudades.size();
    }

    @Override
    public Object getItem(int position) {
        return ciudades.get(position);
    }

    @Override
    public long getItemId(int position) {
        return position;
    }

    @Override
    public View getView(int position, View convertView, ViewGroup parent) {
        if (convertView == null) {
            convertView = LayoutInflater.from(context)
                    .inflate(R.layout.list_item, parent, false);

        }
        Ciudad ciudad = ciudades.get(position);

        TextView txtNombre = convertView.findViewById(R.id.txtNombreCiudad);
        TextView txtPais = convertView.findViewById(R.id.txtPais);

        txtNombre.setText(ciudad.getNombre());
        txtPais.setText(ciudad.getPais());

        return convertView;
    }
}
