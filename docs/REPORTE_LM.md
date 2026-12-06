# Prompts que usamos

1. Un prompt para que acoplara la parte inicial para poder avanzarse en otras dos partes (repartirnos el trabajo), pidiéndole que llegara a verificar que se puede llegar a un modelo MVC manteniendo coherencia con lo que se tenía.

2. Un prompt para pedir código para hacer los test y poder así hacer varias pruebas del proyecto.

3. Un prompt para cómo hacer la vista comforme la lógica que íbamos usando.



# ¿Por qué usamos este tipo de herramientas?

1. Para dividir las partes del proyecto de una forma que pudiéramos trabajar los tres y pudiera guiarnos para mantener coherencia entre cada parte.

2. La vista en Tkinter tiene bastantes detalles (como eventos, lambdas, temporizador con after, etc) y queríamos revisar
una implementación y entenderla paso a paso.

3. La usamos para los test para así saber qué cantidad de pruebas se le pueden aplicar a nuestro proyecto y poder verificar su funcionabilidad.



# ¿Qué parte de la respuesta aceptamos tal cual?

1. Una gran parte de la división que nos recomendó del proyecto.

2. La estructura de `ventana.py`, pues llega a ser bastante confusa.

3. Una gran mayoría de pruebas.



# ¿Qué parte corregimos y descartamos?

1. Descartamos unos cuantos detalles de código conforme íbamos escogiendo los patrones de diseño.

2. No mucho, cambiamos uno que otro diseño visual que preferimos para la interfaz gráfica y adaptamos varias cosas con lo que ya se tenía anteriormente de las otras partes.

3. Varias pruebas las descartamos, pues estaban demás y solo hacía que el código fueran como un banco enorme de pruebas, mas no como algo para comprobar la funcionalidad.



# Casos en que el modelo de lenguaje se equivocó

1. Muy pocas cosas que descartamos, pues al inicio no nos llevaba a un MVC, por lo que tuvimos que especificar en el prompt que las partes terminarían por formar un MVC, y más después, que usaríamos los patrones de diseño que respectivamente implementamos.

2. No presentó equivocaciones.

3. No presentó equivocaciones, aunque quizá desde un inicio le hubiéramos especificado que fueran pruebas suficientes, en lugar de tener que haber borrado varias que nos dio para así no haber demasiadas pruebas.