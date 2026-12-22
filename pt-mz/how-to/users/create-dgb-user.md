---
title: Criar um utilizador de uma DGB
---

% Fuente: sirh, docs/users/usuarios-y-roles.md (secciones «Añadir usuario», «Editar usuario» y «Unidad descentralizada (DGB) frente a la sede»)
% Pantallas: /gestion/users/user/, /gestion/users/user/add/, /gestion/users/user/<id>/change/
% Guion de captura: captures/scripts/create-dgb-user.py

Esta tarefa cria a conta com que uma pessoa de uma DGB entra no SIRH. É feita pelo/a gestor/a de utilizadores da ARA, na área de administração do SIRH (**SIRH - Administration**).

O utilizador precisa do grupo `decentralized_unit` e da sua DGB no campo **Localización hidrológica**. Sem a DGB, não vê nenhuma exploração, processo nem comunicação.

:::{note} Antes de começar
Precisa de uma conta com acesso à área de administração do SIRH e com permissões sobre os utilizadores. Se não as tiver, peça-as à equipa de desenvolvimento do SIRH.
:::

1. Entre na área de administração do SIRH com a sua conta.
2. Em **Users**, clique em **Adicionar user**.

![Lista de utilizadores, com o botão «Adicionar user»](/images/users/create-dgb-user-01-user-list.png)

3. Preencha o formulário:

| Campo | O que escrever |
| --- | --- |
| **Utilizador** | O nome com que a pessoa vai entrar no SIRH. Só letras, números e `@ . + - _`. Distingue maiúsculas e minúsculas. |
| **Palavra-passe** | Uma palavra-passe inicial, com pelo menos 8 caracteres. Não pode ser só números, nem parecida com o nome de utilizador, nem uma palavra-passe muito comum. |
| **Confirmação da palavra-passe** | A mesma palavra-passe. |
| **Localización hidrológica** | A DGB da pessoa. |

![Formulário «Adicionar user» preenchido](/images/users/create-dgb-user-02-add-form.png)

4. Clique em **Gravar**. Abre-se a ficha do novo utilizador.
5. Em **Permissões**, no campo **Grupos**, seleccione `decentralized_unit` na lista **Disponível grupos** e clique na seta para a direita. O grupo passa para a lista **Escolhido grupos**.

![Campo «Grupos» com o grupo decentralized_unit escolhido](/images/users/create-dgb-user-03-groups.png)

6. Em **Informações pessoais**, preencha **Primeiro nome**, **Último nome** e **Endereço de email**. Não são obrigatórios, mas sem endereço de email a pessoa não pode recuperar a palavra-passe se a esquecer.
7. Clique em **Gravar**.

O utilizador fica criado e activo: a caixa **Ativo** vem marcada por omissão.

:::{important} Comunique a palavra-passe
O SIRH não envia nenhum correio ao novo utilizador. Comunique-lhe o nome de utilizador e a palavra-passe inicial por outra via. Se a conta tiver endereço de email, a pessoa pode depois definir uma palavra-passe nova com **Esqueceu-se da senha?**, no ecrã de entrada do SIRH.
:::

:::{warning} Não marque «Status de equipa» nem «Status de superuser»
Um utilizador de uma DGB só trabalha no SIRH. Estas opções dão acesso à área de administração e não são necessárias.
:::
