
package entities;

import jakarta.persistence.*;
import java.io.Serializable;

@Entity
@Table(name = "KNIHA_P33")
public class Kniha implements Serializable {

    private static final long serialVersionUID = 1L;

    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    private Long id;

    private String nazov;

    @ManyToOne
    @JoinColumn(name = "VYDAVATEL_ID")
    private Firma vydavatel;

    public String getNazov() {
        return nazov;
    }

    public void setNazov(String nazov) {
        this.nazov = nazov;
    }

    public Firma getVydavatel() {
        return vydavatel;
    }

    public void setVydavatel(Firma vydavatel) {
        this.vydavatel = vydavatel;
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
