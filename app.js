const express = require('express');
const cors = require('cors');
const app = express();
app.use(cors());
app.use(express.json());

const prices = {
  Laptop: [{dealer:'TechWorld',price:899},{dealer:'BestBuy',price:920},{dealer:'Future Store',price:910}],
  Smartphone: [{dealer:'TechWorld',price:599},{dealer:'BestBuy',price:620},{dealer:'Future Store',price:610}],
  Tablet: [{dealer:'TechWorld',price:399},{dealer:'BestBuy',price:415},{dealer:'Future Store',price:405}]
};

app.get('/', (req,res)=>res.json({service:'dealer-pricing',status:'ok'}));
app.get('/prices/:product', (req,res)=>{
  const product = req.params.product;
  res.json(prices[product] || []);
});
app.get('/price/:product/:dealer', (req,res)=>{
  const list = prices[req.params.product] || [];
  const item = list.find(x => x.dealer.toLowerCase() === req.params.dealer.toLowerCase());
  item ? res.json(item) : res.status(404).json({error:'Price not found'});
});
app.listen(8081,'0.0.0.0',()=>console.log('Dealer Pricing listening on 8081'));
