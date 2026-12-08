
package entities;

import jakarta.persistence.*;
import java.io.Serializable;

@Entity
@Table(name = "FIRMA_P33")
public class Firma implements Serializable {

    private static final long serialVersionUID = 1L;

    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    private Long id;

    private String adresa;

    public String getAdresa() {
        return adresa;
    }

    public void setAdresa(String adresa) {
        this.adresa = adresa;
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
        if (!(object instanceof Firma)) {
            return false;
        }
        Firma other = (Firma) object;
        return id == null ? other.id == null : id.equals(other.id);
    }

    @Override
    public String toString() {
        return "Firma[ id=" + id + " ]";
    }
}
