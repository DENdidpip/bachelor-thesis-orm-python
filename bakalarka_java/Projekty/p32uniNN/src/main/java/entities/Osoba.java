
package entities;

import jakarta.persistence.*;
import java.io.Serializable;

@Entity
@Table(name = "OSOBA_P32")
public class Osoba implements Serializable {

    private static final long serialVersionUID = 1L;

    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    private Long id;

    private String meno;

    public String getMeno() {
        return meno;
    }

    public void setMeno(String meno) {
        this.meno = meno;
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
        if (!(object instanceof Osoba)) {
            return false;
        }
        Osoba other = (Osoba) object;
        return id == null ? other.id == null : id.equals(other.id);
    }

    @Override
    public String toString() {
        return "Osoba[ id=" + id + " ]";
    }
}
