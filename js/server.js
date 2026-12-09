// ⚠️ Código vulnerável de propósito (teste de SAST)
const express = require('express');
const { exec } = require('child_process');
const _ = require('lodash');

const app = express();

// segredo fixo no código
const JWT_SECRET = 'q8Zr2LwT9vXk4mNp7sYb3HdFg6JcQe1A';

// eval com entrada do usuário (RCE)
app.get('/calc', (req, res) => {
  const resultado = eval(req.query.expr);
  res.send('Resultado: ' + resultado);
});

// command injection
app.get('/ping', (req, res) => {
  exec('ping -c 1 ' + req.query.host, (err, stdout) => {
    res.send(stdout);
  });
});

// XSS refletido
app.get('/ola', (req, res) => {
  res.send('<h1>Olá ' + req.query.nome + '</h1>');
});

// prototype pollution via lodash antigo
app.post('/config', express.json(), (req, res) => {
  const cfg = _.merge({}, req.body);
  res.json(cfg);
});

app.listen(3000, () => console.log('ouvindo na 3000, segredo=' + JWT_SECRET));
