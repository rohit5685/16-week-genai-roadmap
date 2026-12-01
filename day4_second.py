models = [("mini", 4000), ("standard", 16000), ("large", 128000)]

def fitting_models(tokens, models):
   model_names= [model for model,tok in models if tok>=tokens]
   return model_names
print(fitting_models(15000, models))