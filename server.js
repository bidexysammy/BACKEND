require("dotenv").config();

const express = require("express");
const app = express();
app.use(express.json());
const PORT = process.env.PORT;

app.get("/", (req, res) => {
    res.send("My Week 2 API!");
});

app.post("/user", (req, res) => {
   const {name, email} = req.body;
   if (!name || !email) return res.status(400).json({ error: "Please check name or email"});
   res.status(200).json({ message: `Successfully Registered at ${name} ${email}` });  
   console.log(req.body);

});
app.get("/user/:id", (req, res) => {
    res.json({id: req.params.id})
});
app.listen(PORT, () => {
    console.log(`Server listening at http://localhost:${PORT}`)
});