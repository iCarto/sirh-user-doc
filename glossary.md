# Glosario para los materiales de ayuda

Este glosario sirve para escribir los materiales de ayuda con los mismos términos que muestra la interfaz de SIRH y del Portal do Utente, y para entender qué significa cada concepto antes de explicarlo.

- **Definiciones:** en español, el idioma de trabajo del equipo.
- **Términos de la interfaz:** en inglés para `en-sz/` (Eswatini) y en portugués para `pt-mz/` (Mozambique).
- **Origen:** adaptado de `docs/glossary.md` del repo `sirh` (versión del 13/11/2026, commit `686923276`). Se han quitado las referencias al código y a la API, y se han añadido las reglas de redacción que afectan a los materiales.
- **Mantenimiento:** si cambia el glosario de `sirh`, se revisa este. Si un término de la interfaz cambia, manda lo que dicen los catálogos de traducción (`.po`) de los repos de código.

---

## Cómo usar este documento

1. **Tabla de términos por idioma:** qué término usar en los materiales de cada país.
1. **Reglas de redacción:** cómo usar los términos en contexto, la ortografía portuguesa y los falsos amigos.
1. **Conceptos:** qué significa cada término, para redactar explicaciones y no confundir conceptos parecidos.

Para la etiqueta exacta de un botón o campo, busca su texto en inglés en el `.po` del idioma: la tabla recoge los conceptos, no todas las etiquetas.

---

## Términos por idioma

| Concepto (es)                                     | Inglés (`en-sz/`)                      | Portugués (`pt-mz/`)                                       | Sinónimos que no se usan en los materiales                                       |
| ------------------------------------------------- | -------------------------------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------------- |
| SIRH                                              | SIRH                                   | SIRH                                                       | núcleo SIRH, backoffice                                                          |
| Portal do Utente (Oficina Virtual)                | — (no existe en Eswatini)              | Portal do Utente                                           | Oficina Virtual, OV, Customer Portal, SCP, PU                                    |
| Utente                                            | water user                             | utente                                                     | usuario de agua, titular, wateruser                                              |
| Usuario (de la aplicación)                        | user                                   | utilizador (nunca «usuario» ni «usuário»)                  | —                                                                                |
| Usuario del Portal                                | —                                      | utilizador do Portal do Utente                             | usuario OV, cuenta OV, cuenta SCP                                                |
| Gestor de usuarios (de la ARA)                    | user manager (pendiente de confirmar)  | gestor de utilizadores (da ARA)                            | administrador de la ARA, administrador, admin                                    |
| Área de administración de SIRH (Django Admin)     | SIRH administration (pendiente de confirmar) | área de administração do SIRH                        | Django Admin, admin, gestión, backoffice                                         |
| Institución                                       | JRBA                                   | ARA                                                        | interno, equipo interno, tramitador                                              |
| Unidad descentralizada                            | decentralized unit                     | DGB                                                        | DU                                                                               |
| Explotación                                       | operation area                         | exploração                                                 | área de explotación, área de exploração                                          |
| Licencia                                          | permit                                 | licença                                                    | permiso, license, licence                                                        |
| Concesión (tipo de licencia)                      | concession                             | concessão                                                  | —                                                                                |
| Procedimiento                                     | procedure                              | processo (nunca «procedimento»)                            | expediente, trámite                                                              |
| Comunicación (en la documentación, contribución)  | communication · external communication | comunicação · comunicação externa                          | contribución, aportación, gestión                                                |
| Solicitud                                         | application                            | pedido                                                     | petición del utente                                                              |
| Solicitud de renovación                           | renewal application                    | pedido de renovação                                        | —                                                                                |
| Requerimiento                                     | request                                | solicitação                                                | petición de la institución                                                       |
| Solicitante                                       | applicant                              | requerente                                                 | —                                                                                |
| Facturación                                       | billing                                | facturação                                                 | —                                                                                |
| Factura                                           | invoice                                | factura                                                    | —                                                                                |
| Contacto                                          | contact                                | contacto                                                   | —                                                                                |
| Notificación                                      | notification                           | notificação                                                | —                                                                                |
| Alerta                                            | alert                                  | alerta                                                     | aviso en pantalla                                                                |
| Recordatorio de caducidad                         | permit expiry reminder                 | lembrete de fim de validade da licença                     | aviso de caducidad                                                               |

---

## Reglas de redacción

### Uso de los términos en contexto

- **Communication / comunicação** es el término genérico para cualquier comunicación, sea solicitud o requerimiento. La forma larga **external communication / comunicação externa** se usa cuando se habla de ella fuera de su propio contexto (por ejemplo, avisos en la ficha de un procedimiento); la forma corta, cuando el contexto ya es la propia comunicación (diálogos, detalle).
- **Applicant / requerente** designa siempre al externo (DGB o utente), tanto si inicia la comunicación (solicitud) como si recibe un requerimiento.
- **Utilizador** es quien usa una aplicación (SIRH o Portal). No confundir con **utente**, el usuario de agua.
- **Gestor de utilizadores** es quien gestiona las cuentas en la gestión de SIRH. No se le llama «administrador», para no confundirlo con el rol `administration`.
- **Portal do Utente** es el nombre del Portal en los materiales de Mozambique. En los materiales en inglés no se menciona, porque Eswatini no tiene Portal.

### Ortografía portuguesa

- **Siempre la ortografía anterior al Acordo Ortográfico de 1990**, como en la interfaz. Se mantienen las consonantes «mudas» y los guiones de la norma anterior: acção (no ação), actual, activo, actualizar, seleccionar, selecção, direcção, redireccionar, objecto, exacto, factura, contacto, infra-estrutura.
- **Sin formas brasileñas:** ni você, ni usuário, ni registrar.
- **Doble género al hablar de personas**, como en la interfaz: «o/a requerente», «do/a requerente», «à/ao requerente».

### Falsos amigos

- es «procedimiento» / en **procedure** se traduce como pt **processo**, **no** «procedimento».
- pt **solicitação** = requerimiento (lo envía la institución), **no** solicitud. La solicitud en pt es **pedido**.
- en **request** = requerimiento, **no** solicitud. La solicitud en en es **application**.
- pt **requerente** = solicitante (el externo), **no** quien emite un requerimiento.
- es «usuario» (de la aplicación) se traduce como pt **utilizador**; es «usuario de agua» como pt **utente**.

---

## Conceptos

### Personas y organizaciones

#### Utente

- **Qué es:** persona o entidad titular de derechos de uso de agua (o de vertido) registrada en SIRH. Es a quien pertenecen las explotaciones, licencias, procedimientos y facturas.
- **En la interfaz (en / pt):** water user / utente o utente de água
- **No confundir con:** usuario del Portal (la cuenta con la que se entra en el Portal) ni con usuario de la aplicación (pt «utilizador»).

#### Usuario del Portal

- **Qué es:** cuenta con la que un utente entra en el Portal do Utente. Cada cuenta está vinculada a **un** utente de SIRH mediante su NUIT. Se crea y se gestiona en el Django Admin del Portal.
- **En la interfaz (pt):** utilizador do Portal do Utente
- **No confundir con:** utente. Un utente puede no tener cuenta en el Portal; una cuenta del Portal siempre pertenece a un utente.

#### Usuario (de la aplicación)

- **Qué es:** persona que usa una aplicación (SIRH o el Portal), sin indicar si es utente o personal de la institución.
- **En la interfaz (en / pt):** user / utilizador. En portugués siempre **utilizador**, nunca «usuario» ni «usuário».
- **No confundir con:** utente o usuario de agua (pt «utente» o «utente de água», en «water user»).

#### Gestor de usuarios

- **Qué es:** usuario de la institución con acceso a la gestión de SIRH (el Django Admin) y permisos sobre los usuarios. Da de alta, modifica y desactiva las cuentas del resto de su equipo y les asigna sus roles. Suele haber uno por ARA. El acceso y los permisos se los da el equipo de desarrollo.
- **En los materiales (en / pt):** user manager (pendiente de confirmar) / gestor de utilizadores; con la institución, «gestor de utilizadores da ARA».
- **No confundir con:** el rol `administration`, que da todos los permisos en la aplicación pero ninguno en la gestión. Un usuario puede tener uno sin el otro.

#### Institución

- **Qué es:** el personal de la autoridad de aguas que tramita en SIRH. Gestiona los procedimientos y envía los requerimientos.
- **En los materiales:** ARA en Mozambique y JRBA en Eswatini. Los gestores de usuarios son siempre personal de la institución.
- **No confundir con:** unidad descentralizada, que en las comunicaciones actúa como externo.

#### ARA (Administração Regional de Águas)

- **Qué es:** autoridad regional de aguas de **Mozambique**. Hay tres: ARA-Sul, ARA-Centro y ARA-Norte. Cada una tiene su propio SIRH y su propio Portal.
- **No confundir con:** DGB, que es una unidad dentro de una ARA.

#### Unidad descentralizada / DGB

- **Qué es:** unidad organizativa descentralizada dentro de una institución. Desde SIRH puede iniciar comunicaciones dirigidas a la institución, y en ellas actúa como externo.
- **En la interfaz (en / pt):** decentralized unit / DGB (Divisão de Gestão da Bacia), el nombre que recibe en Mozambique.
- **No confundir con:** ARA (la institución, de nivel superior).

#### Solicitante

- **Qué es:** el externo (DGB o utente) en una comunicación, tanto cuando la inicia (solicitud) como cuando recibe un requerimiento.
- **En la interfaz (en / pt):** applicant / requerente
- **No confundir con:** la institución, que es quien envía los requerimientos.

### Aplicaciones

#### SIRH

- **Qué es:** la aplicación interna con la que trabaja la institución. Contiene los datos de referencia: utentes, explotaciones, licencias, procedimientos, comunicaciones y facturación.
- **No confundir con:** el Portal do Utente, que solo muestra y envía datos a SIRH.

#### Portal do Utente

- **Qué es:** aplicación web para los utentes, donde consultan su información, presentan solicitudes, responden a requerimientos y se comunican con la institución. Es independiente de SIRH, pero trabaja con sus datos. Solo existe en Mozambique.
- **En el equipo también se llama:** Oficina Virtual, OV o Customer Portal. En los materiales se usa siempre «Portal do Utente».
- **No confundir con:** SIRH.

#### Django Admin

- **Qué es:** herramienta de administración de cada aplicación. Hay dos distintos, cada uno con su dirección y sus credenciales: el de SIRH (usuarios de SIRH) y el del Portal (usuarios del Portal, con correo de activación).
- **En los materiales (en / pt):** el de SIRH es la **SIRH administration** (pendiente de confirmar) / **área de administração do SIRH**. La primera vez que se menciona en un how-to se añade el título que muestra la pantalla: «SIRH - Administration». En los materiales no se dice «Django Admin».
- **En `docs/users`:** la gestión.

### Datos y gestiones

#### Explotación

- **Qué es:** unidad de aprovechamiento de agua (o de vertido) de un utente. Agrupa sus licencias, procedimientos y facturación.
- **En la interfaz (en / pt):** operation area / exploração
- **Términos que no se usan:** exploración, área de explotación, área de exploração.

#### Licencia

- **Qué es:** autorización administrativa de uso de agua o de vertido, vinculada a una explotación. Según su tipo, puede ser una concesión.
- **En la interfaz (en / pt):** permit / licença
- **No confundir con:** la solicitud de licencia (la petición previa) ni con el procedimiento en curso.

#### Procedimiento

- **Qué es:** expediente administrativo formal en SIRH (por ejemplo, una concesión o una renovación). El utente consulta su estado en el Portal, pero no lo crea directamente: lo inicia con una solicitud.
- **En la interfaz (en / pt):** procedure / processo
- **No confundir con:** comunicación, solicitud, requerimiento ni licencia.

#### Comunicación

- **Qué es:** cada intercambio entre la institución y el externo durante la tramitación, con su propio estado: solicitudes y requerimientos. Puede existir sin procedimiento (por ejemplo, una solicitud inicial antes de abrir el expediente).
- **En la interfaz (en / pt):** communication o external communication / comunicação o comunicação externa (ver [Uso de los términos en contexto](#uso-de-los-términos-en-contexto)).
- **En la documentación técnica (`docs/users`):** contribución.
- **No confundir con:** procedimiento.

#### Solicitud

- **Qué es:** comunicación **iniciada por el utente** desde el Portal: una solicitud de licencia nueva o una solicitud de renovación. Una solicitud de licencia nueva puede ser para una explotación nueva o para una existente; en ese caso se abre desde la ficha de la explotación y queda vinculada a ella.
- **En la interfaz (en / pt):** application / pedido. Quien la presenta es el solicitante (applicant / requerente).
- **No confundir con:** requerimiento (pt «solicitação», falso amigo), procedimiento ni licencia.

#### Requerimiento

- **Qué es:** comunicación **iniciada por la institución** sobre un procedimiento existente, para pedir algo al solicitante. El solicitante responde con comentarios, documentos o datos; no puede crear requerimientos.
- **En la interfaz (en / pt):** request / solicitação
- **No confundir con:** una solicitud que está pendiente de respuesta del utente: si la inició el utente, sigue siendo una solicitud.

#### Lo solicitado

- **Qué es:** lo que la institución pide al externo cada vez que le pasa el turno: documentación, datos o ambos. Se aplica a solicitudes y requerimientos, y puede cambiar en cada vuelta. El detalle de lo pedido va en el comentario.
- **En la interfaz (pt):** «Docs. solicitados», «Info. solicitada».
- **No confundir con:** el tipo de comunicación (solicitud o requerimiento), que no cambia.

#### Trámite

- **Qué es:** término coloquial para cualquier gestión administrativa en curso. En los materiales hay que **concretar** si se habla de solicitud, requerimiento o procedimiento.

### Avisos y correos

#### Notificación

- **Qué es:** mensaje que el sistema **envía** por correo a alguien cuando ocurre algo que le afecta (por ejemplo, un requerimiento enviado o una licencia a punto de caducar). Queda registrada con su destinatario y el resultado del envío.
- **En la interfaz (en / pt):** notification / notificação
- **No confundir con:** alerta, que solo se muestra en pantalla.

#### Alerta

- **Qué es:** aviso en pantalla, calculado al consultar, sobre algo que requiere atención (por ejemplo, un utente sin contactos o licencias a punto de caducar en el panel del Portal). No se envía ni se guarda.
- **En la interfaz (en / pt):** alert / alerta
- **No confundir con:** notificación.

#### Recordatorio de caducidad

- **Qué es:** notificación al utente cuando faltan determinados días para que caduquen una o varias de sus licencias. Recibe un único correo con todas ellas.
- **En la interfaz (en / pt):** permit expiry reminder / lembrete de fim de validade da licença
- **No confundir con:** las alertas de caducidad del panel del Portal, que se cuentan en meses y se calculan al consultar.

#### Correo devuelto

- **Qué es:** correo que no se ha podido entregar, por ejemplo porque la dirección no existe. Si la devolución es definitiva, el proveedor de correo bloquea la dirección y no se le envían más correos hasta que el equipo técnico la libera.
- **En la interfaz (en / pt):** bounced / devolvida
