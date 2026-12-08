
package entities;

import jakarta.persistence.*;
import java.io.Serializable;
import java.util.List;

@Entity
@Table(name = "KNIHA_P32")
public class Kniha implements Serializable {

    private static final long serialVersionUID = 1L;

    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    private Long id;

    private String nazov;

    @JoinTable(
            name = "KNIHA_OSOBA_P32",
            joinColumns = @JoinColumn(name = "KNIHA_ID"),
            inverseJoinColumns = @JoinColumn(name = "OSOBA_ID")
    )
    private List<Osoba> autori;

    public String getNazov() {
        return nazov;
    }

    public void setNazov(String nazov) {
        this.nazov = nazov;
    }

    public List<Osoba> getAutori() {
        return autori;
    }

    public void setAutori(List<Osoba> autori) {
        this.autori = autori;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    @Override
    public int hashCode() {
        return id != null ? id.hashCode() : 0;
    }

    @Override
    public boolean equals(Object object) {
        if (!(object instanceof Kniha)) {
            return false;
        }
        Kniha other = (Kniha) object;
        return id == null ? other.id == null : id.equals(other.id);
    }

    @Override
    public String toString() {
        return "Kniha[ id=" + id + " ]";
    }
}
