while True:
  meme_dict = {
              "CRINGE": "Garip ya da utandırıcı bir şey",
              "LOL": "Komik bir şeye verilen cevap",
              "ROFL":"bir şakaya karşılık cevap",
              "SHEESH":"onaylamak",
              "CREEPY":"KORKUNÇ",
              }
  
  
  
  
  word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")
  
  
  if word in meme_dict.keys():
      # Kelime eşleşiyorsa ne yapmalıyız?
      meaning = meme_dict[word]
      print("Anlamı:",meaning)
  else:
      # Kelime eşleşmiyorsa ne yapmalıyız?
      print("maalesef bu kelimeyi bilmiyorum")
