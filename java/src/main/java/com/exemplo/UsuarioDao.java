package com.exemplo;

import java.security.MessageDigest;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.Statement;
import java.util.Random;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

// ⚠️ Código vulnerável de propósito (teste de SAST)
public class UsuarioDao {

    private static final Logger LOG = LogManager.getLogger(UsuarioDao.class);

    // senha fixa no código
    private static final String DB_PASSWORD = "Sup3rS3nh@Fixa2024";

    public boolean login(String usuario, String senha) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:mysql://localhost/app", "root", DB_PASSWORD);
        Statement st = conn.createStatement();
        // SQL injection: concatenação direta
        String sql = "SELECT * FROM usuarios WHERE login = '" + usuario + "' AND senha = '" + md5(senha) + "'";
        ResultSet rs = st.executeQuery(sql);
        // log de entrada do usuário (Log4Shell com log4j 2.14.1)
        LOG.info("Tentativa de login: " + usuario);
        return rs.next();
    }

    // hash fraco
    public String md5(String valor) throws Exception {
        MessageDigest md = MessageDigest.getInstance("MD5");
        byte[] digest = md.digest(valor.getBytes());
        StringBuilder sb = new StringBuilder();
        for (byte b : digest) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }

    // gerador previsível para token de sessão
    public String gerarToken() {
        Random r = new Random();
        return Long.toHexString(r.nextLong());
    }

    public void lerArquivo(String nome) {
        try {
            java.io.File f = new java.io.File("/var/app/uploads/" + nome);
            java.io.FileInputStream in = new java.io.FileInputStream(f);
            in.read();
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
