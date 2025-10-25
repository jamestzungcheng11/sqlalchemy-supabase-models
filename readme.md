#classe user ela tem tipo identificador serve para o identificador do usuario
#name ela tem o nome do usuario tendo como identificador como o string 
#last_name, ela seria o sobrenome que possue o identificador no caso como o string
email nessa caso ela usa como unique porque as pessoas diferentes nao podem ter o mesmo tipo do email , tendo campo de nullable serve porque eles nao podem deixar os campos em branco 
#claase adrreses possuem tambem o campo id,street ela seria o campo de rua zip_code seria  campo de numero da rua user_id ela seria chave estrangeira pra poder integrar os campos de bancos diferentes por isso user_id=Column(Integer, ForeignKey("users.id")),user=relationship("User",back_populates="addresses")Essa linha está dentro da classe UserAddresses, e significa que cada endereço pertence a um usuário ou seja ela chama o usuario o usario faz o mesmo pra poder interligando os bancos  addresses=relationship("UserAddresses", back_populates="users").

DATABASE_URL = "postgresql://postgres.vmajfirbivpnhnbderpj:j20000709@aws-1-us-east-1.pooler.supabase.com:6543/postgres"
esse campo e usado para poder , realizar a integracao do banco de dados superbase aonde ele integra o banco usando o codigo que e criado , ele aparece no superdatabase 

  
class School(Base):
    __tablename__ = "school"
    
    id= Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False)
    cnpj=Column(String, unique=True, nullable=False)
    address=Column(String, nullable=False)
    students=relationship("Student",back_populates="school")
a classe escola, ela tem id,nome cnpj, addreses no caso ele tenta integrar com a classe estudantes e realiza o relationships 

   
class Student(Base):
    __tablename__ ="student"
    
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False)
    age=Column(Integer, nullable=False)
    registration=Column(Integer, unique=True, nullable=False)
    school_id=Column(Integer, ForeignKey("school.id"))
    school=relationship("School",back_populates="students")
a classe students ela tem campos de id, que e inteiro chave primaria e index, nome , idade, ai registration no cao seria o campo de matricula, o campo de school_id, ela significa o chave estrangeira pra ligaar com estudantes com a classe escolas e relationships serve para ,fica dentro da classe School, e ela faz exatamente o mesmo tipo de ligação que vimos antes com User e UserAddresses, mas agora entre escola e alunos.
Vamos entender direitinho

    
Base.metadata.create_all(bind=engine) , ao principio usei a conexao entre o usuario e o endereco , logo depois atualizaei banco de escola e estudantes ela serve para que o superbase consegue atualziar os novos bancos dados .
