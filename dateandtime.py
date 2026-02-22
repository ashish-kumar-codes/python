letter = '''
dear <|name|>
              you are selected 
              <|date|> '''

print(letter.replace("<|name|>","ashish").replace("<|date|>", "24 oct 2026"))    